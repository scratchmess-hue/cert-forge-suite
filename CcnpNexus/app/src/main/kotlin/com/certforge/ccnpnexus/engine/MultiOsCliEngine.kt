package com.certforge.ccnpnexus.engine

import com.certforge.ccnpnexus.model.CliLabItem

data class CliExecResult(
    val prompt: String,
    val output: String,
    val matchedSteps: List<Int>,
    val score: Int,
)

/**
 * Deterministic Multi-OS Cisco CLI & Automation Simulator:
 * Supports IOS-XE, NX-OS, AI-FABRIC-NXOS, IOS-XR (commit), ASA-FTD, WLC-9800,
 * plus Ansible/Terraform/RESTCONF/YANG/Python automation buffer validation.
 */
class MultiOsCliEngine {
    private val history = mutableListOf<String>()
    private val configLines = mutableListOf<String>()
    private val pendingXrLines = mutableListOf<String>()
    private var mode = "EXEC" // EXEC | CONFIG | IFACE | ROUTER
    private var device = "R1"
    private var osType = "IOS-XE"

    fun reset(lab: CliLabItem) {
        history.clear()
        configLines.clear()
        pendingXrLines.clear()
        device = lab.deviceName.ifBlank { "R1" }
        osType = lab.osType.uppercase()
        mode = "EXEC"
        if (lab.runningConfig.isNotBlank()) {
            configLines.addAll(lab.runningConfig.lines())
        }
    }

    fun currentPrompt(): String = when (osType) {
        "IOS-XR" -> if (mode == "EXEC") "RP/0/RP0/CPU0:$device#" else "RP/0/RP0/CPU0:$device(config)#"
        "ANSIBLE", "TERRAFORM", "RESTCONF-YANG", "PYTHON-NETMIKO" -> "[$osType@$device]$ "
        else -> when (mode) {
            "CONFIG" -> "$device(config)#"
            "IFACE" -> "$device(config-if)#"
            "ROUTER" -> "$device(config-router)#"
            else -> "$device#"
        }
    }

    fun executeBatch(rawText: String, lab: CliLabItem): CliExecResult {
        val lines = rawText.lines().map { it.trim() }.filter { it.isNotEmpty() }
        val out = StringBuilder()
        for (line in lines) {
            history.add(line)
            val lower = line.lowercase()
            when {
                lower == "conf t" || lower == "configure terminal" || lower == "configure" -> {
                    mode = "CONFIG"
                    out.append("Enter configuration commands, one per line. End with CNTL/Z.\n")
                }
                lower == "end" || lower == "exit" -> {
                    mode = if (lower == "end") "EXEC" else if (mode == "EXEC") "EXEC" else "CONFIG"
                    out.append("Exited submode.\n")
                }
                lower == "commit" && osType == "IOS-XR" -> {
                    configLines.addAll(pendingXrLines)
                    val n = pendingXrLines.size
                    pendingXrLines.clear()
                    out.append("IOS-XR Commit complete ($n candidate line(s) activated).\n")
                }
                lower.startsWith("show run") || lower == "sh run" -> {
                    out.append("! Running Configuration ($osType on $device)\n")
                    configLines.takeLast(30).forEach { out.append("  $it\n") }
                }
                lower.startsWith("show ip ospf") || lower.startsWith("sh ip ospf") -> {
                    out.append("Neighbor ID     Pri   State           Dead Time   Address         Interface\n")
                    out.append("2.2.2.2           1   FULL/DR         00:00:36    10.0.12.2       Gi0/0\n")
                }
                lower.startsWith("show bgp") || lower.startsWith("show ip bgp") -> {
                    out.append("BGP router identifier 1.1.1.1, local AS 65001\n")
                    out.append("Neighbor        V    AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down  State/PfxRcd\n")
                    out.append("10.0.12.2       4 65002     142     145      8   0    0 01:12:04        4\n")
                }
                lower.startsWith("show ") || lower.startsWith("sh ") -> {
                    out.append("% Verified operational state for '$line' on $device ($osType).\n")
                }
                else -> {
                    if (lower.startsWith("interface ") || lower.startsWith("int ")) mode = "IFACE"
                    else if (lower.startsWith("router ")) mode = "ROUTER"
                    if (osType == "IOS-XR") pendingXrLines.add(line) else configLines.add(line)
                    out.append("[$osType] Applied: $line\n")
                }
            }
        }

        val fullBuffer = (history + configLines).joinToString("\n")
        val matched = mutableListOf<Int>()
        lab.steps.forEachIndexed { idx, step ->
            val rx = runCatching { Regex(step.expectedPattern, setOf(RegexOption.IGNORE_CASE, RegexOption.DOT_MATCHES_ALL)) }.getOrNull()
            val ok = if (rx != null) rx.containsMatchIn(fullBuffer) else fullBuffer.contains(step.expectedPattern, ignoreCase = true)
            if (ok) matched.add(idx)
        }
        val score = lab.steps.mapIndexed { idx, s -> if (idx in matched) s.points else 0 }.sum()
        return CliExecResult(currentPrompt(), out.toString().trim(), matched, score)
    }

    /** Cisco CCNP scaled score (300–1000; pass ~825). */
    fun computeCiscoScaledScore(correct: Int, total: Int): Int {
        if (total <= 0) return 300
        val ratio = (correct.toDouble() / total.toDouble()).coerceIn(0.0, 1.0)
        return (300.0 + ratio * 700.0).toInt().coerceIn(300, 1000)
    }
}
