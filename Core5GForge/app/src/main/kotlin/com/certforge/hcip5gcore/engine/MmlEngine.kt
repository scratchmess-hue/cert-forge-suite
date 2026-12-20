package com.certforge.hcip5gcore.engine

import com.certforge.hcip5gcore.model.LabItem

data class MmlExecutionResult(
    val command: String,
    val success: Boolean,
    val retCode: Int,
    val output: String,
    val matchedStepIndices: List<Int>,
)

/**
 * Deterministic Huawei 5GC MML Commissioning & Alarm Troubleshooting Simulator.
 * Supports UNC (AMF/SMF/NSSF/NRF), UDG (UPF), UDM, UPCF, SPS/BSF MML commands.
 */
class MmlEngine {
    private val supportedVerbs = setOf("ADD", "MOD", "LST", "DSP", "RMV", "SET", "ACT", "DEA", "RST", "PING", "TRC")
    private val knownObjects = setOf(
        "UPAREA", "PNFDNN", "PNFNS", "IPADDR", "DMPEER", "DMLKS", "DMLNK", "KI",
        "NFPROFILE", "NRFPROFILE", "N2LINK", "N4LINK", "SBIANF", "SBILINK", "DNN",
        "SNSSAI", "TAI", "GUAMI", "PLMN", "SCTPLNK", "SCTPPARA", "IPRT", "UPF",
        "AMF", "SMF", "UDM", "PCF", "NSSF", "BSF", "SUB", "IMSI", "SUPI", "ALARM",
        "ALM", "KPI", "SESSION", "PDU", "PFCP", "NGAP", "HTTP2", "SLICE", "QOS",
        "5QI", "PCCRULE", "VOLTE", "EPSFB", "N26", "PEER", "ROUTE", "DMRTE",
    )

    private val stateTables = mutableMapOf<String, MutableList<Map<String, String>>>()
    private val history = mutableListOf<String>()

    fun reset(neType: String = "UNC") {
        stateTables.clear()
        history.clear()
        stateTables["IPADDR"] = mutableListOf(
            mapOf("NE" to neType, "IP" to "10.50.1.10", "MASK" to "255.255.255.0", "IF" to "N2_SBI_0"),
        )
        stateTables["UPAREA"] = mutableListOf(
            mapOf("AREANAME" to "DEFAULT_UPAREA", "TAC" to "000101", "UPF" to "UDG_01"),
        )
    }

    fun getHistory(): List<String> = history.toList()

    fun execute(rawInput: String, neType: String, lab: LabItem? = null): MmlExecutionResult {
        val cmd = rawInput.trim().removeSuffix(";").trim()
        if (cmd.isEmpty()) {
            return MmlExecutionResult(rawInput, false, 1001, "RETCODE = 1001 Empty MML command.", emptyList())
        }
        history.add("$cmd;")

        val colonIdx = cmd.indexOf(':')
        val header = (if (colonIdx >= 0) cmd.substring(0, colonIdx) else cmd).trim().uppercase()
        val paramsPart = if (colonIdx >= 0) cmd.substring(colonIdx + 1).trim() else ""
        val tokens = header.split(Regex("\\s+"))
        if (tokens.size < 2) {
            return MmlExecutionResult(
                cmd,
                false,
                1002,
                "%%$cmd;%%\nRETCODE = 1002 Syntax error: Expected '<VERB> <OBJECT>: KEY=VAL,...;'",
                evaluateMatchedSteps(lab),
            )
        }

        val verb = tokens[0]
        val obj = tokens[1]
        if (verb !in supportedVerbs) {
            return MmlExecutionResult(
                cmd,
                false,
                1003,
                "%%$cmd;%%\nRETCODE = 1003 Unsupported MML verb '$verb'. Valid: ${supportedVerbs.joinToString()}",
                evaluateMatchedSteps(lab),
            )
        }

        val params = parseParams(paramsPart)
        val out = StringBuilder()
        out.append("+++    $neType-5GC    2026-12-20 00:00:00\n")
        out.append("O&M    #1042\n")
        out.append("%%$cmd;%%\n")

        when (verb) {
            "ADD" -> {
                val list = stateTables.getOrPut(obj) { mutableListOf() }
                val rec = params.ifEmpty { mapOf("OBJECT" to obj, "STATUS" to "CREATED") }
                list.add(rec)
                out.append("RETCODE = 0  Operation succeeded.\n")
                out.append("Added $obj record on $neType (${rec.entries.joinToString { "${it.key}=${it.value}" }}).\n")
            }
            "MOD", "SET" -> {
                val list = stateTables.getOrPut(obj) { mutableListOf() }
                if (list.isEmpty()) list.add(params.toMutableMap()) else list[list.lastIndex] = list.last() + params
                out.append("RETCODE = 0  Operation succeeded.\n")
                out.append("Modified $obj parameters (${params.entries.joinToString { "${it.key}=${it.value}" }}).\n")
            }
            "RMV" -> {
                val list = stateTables[obj]
                val removed = if (!list.isNullOrEmpty()) {
                    list.removeAt(list.lastIndex)
                    1
                } else 0
                out.append("RETCODE = 0  Operation succeeded.\n")
                out.append("Removed $removed record(s) from $obj.\n")
            }
            "LST", "DSP" -> {
                val list = stateTables[obj].orEmpty()
                out.append("RETCODE = 0  Operation succeeded.\n")
                if (list.isEmpty()) {
                    out.append("Display $obj Status: ACTIVE (NE=$neType, KnownObject=${obj in knownObjects})\n")
                    out.append("(Number of results = 1)\n")
                } else {
                    list.forEachIndexed { idx, row ->
                        out.append("[${idx + 1}] ${row.entries.joinToString(" | ") { "${it.key}=${it.value}" }}\n")
                    }
                    out.append("(Number of results = ${list.size})\n")
                }
            }
            else -> {
                out.append("RETCODE = 0  Operation succeeded ($verb $obj on $neType).\n")
            }
        }
        out.append("---    END")
        return MmlExecutionResult(cmd, true, 0, out.toString(), evaluateMatchedSteps(lab))
    }

    fun evaluateMatchedSteps(lab: LabItem?): List<Int> {
        if (lab == null) return emptyList()
        val matched = mutableListOf<Int>()
        lab.steps.forEachIndexed { idx, step ->
            val regex = runCatching { Regex(step.expectedPattern, RegexOption.IGNORE_CASE) }.getOrNull()
            val ok = history.any { h ->
                if (regex != null) regex.containsMatchIn(h)
                else h.contains(step.expectedPattern, ignoreCase = true)
            }
            if (ok) matched.add(idx)
        }
        return matched
    }

    fun computeScore(lab: LabItem): Int {
        val matched = evaluateMatchedSteps(lab).toSet()
        return lab.steps.mapIndexed { idx, step -> if (idx in matched) step.points else 0 }.sum()
    }

    private fun parseParams(part: String): Map<String, String> {
        if (part.isBlank()) return emptyMap()
        val map = linkedMapOf<String, String>()
        part.split(',').forEach { token ->
            val eq = token.indexOf('=')
            if (eq > 0) {
                val k = token.substring(0, eq).trim().uppercase()
                val v = token.substring(eq + 1).trim().trim('"')
                if (k.isNotEmpty()) map[k] = v
            }
        }
        return map
    }
}
