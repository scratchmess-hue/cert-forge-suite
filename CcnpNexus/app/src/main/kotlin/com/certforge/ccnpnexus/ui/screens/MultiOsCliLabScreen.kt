package com.certforge.ccnpnexus.ui.screens

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.certforge.ccnpnexus.di.CcnpContainer
import com.certforge.ccnpnexus.model.CliLabItem
import com.certforge.ccnpnexus.ui.theme.*

@Composable
fun MultiOsCliLabScreen(container: CcnpContainer) {
    val domains = remember { container.repository.getDomains() }
    var trackFilter by remember { mutableStateOf("ALL") }
    var refreshKey by remember { mutableIntStateOf(0) }
    val labs = remember(trackFilter, refreshKey) { container.repository.getCliLabs(trackFilter) }
    var activeLab by remember { mutableStateOf<CliLabItem?>(null) }

    if (activeLab != null) {
        val lab = activeLab!!
        var cmdText by remember(lab.id) { mutableStateOf("") }
        var consoleLog by remember(lab.id) { mutableStateOf("Connected to ${lab.deviceName} (${lab.osType}) — Offline Stateful Topology Engine\nEnter single or multi-line CLI/IaC commands below.\n") }
        var matched by remember(lab.id) { mutableStateOf<Set<Int>>(emptySet()) }
        var score by remember(lab.id) { mutableIntStateOf(0) }
        var showSol by remember(lab.id) { mutableStateOf(false) }

        LaunchedEffect(lab.id) { container.cliEngine.reset(lab) }

        val maxPts = lab.steps.sumOf { it.points }.coerceAtLeast(100)
        val quickSnippets = listOf("conf t", "show running-config", "show ip ospf neighbor", "show ip bgp summary", "commit", "end")

        LazyColumn(
            modifier = Modifier.fillMaxSize().background(TermBg).padding(horizontal = 14.dp),
            contentPadding = PaddingValues(vertical = 10.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp),
        ) {
            item {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                    OutlinedButton(onClick = { activeLab = null }) { Text("<- 44 Labs") }
                    Text("${lab.osType} • SCORE $score/$maxPts", color = if (score >= 80) TermEmerald else CiscoSky, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                }
            }
            item {
                Card(colors = CardDefaults.cardColors(containerColor = TermCard), modifier = Modifier.fillMaxWidth()) {
                    Column(Modifier.padding(12.dp)) {
                        Text("${lab.deviceName} [${lab.osType}] • ${lab.title}", color = CiscoSky, fontWeight = FontWeight.Bold, fontSize = 14.sp)
                        Spacer(Modifier.height(4.dp))
                        Text(lab.scenarioMd, color = TermText, fontSize = 13.sp)
                    }
                }
            }
            item {
                Text("LABLET RUBRIC (${matched.size}/${lab.steps.size} VERIFIED)", color = TermEmerald, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                Spacer(Modifier.height(4.dp))
                Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    lab.steps.forEachIndexed { idx, step ->
                        val ok = idx in matched
                        Row(
                            Modifier.fillMaxWidth()
                                .background(if (ok) TermEmerald.copy(alpha = 0.14f) else TermSurface, RoundedCornerShape(8.dp))
                                .border(1.dp, if (ok) TermEmerald else TermCard, RoundedCornerShape(8.dp))
                                .padding(8.dp),
                        ) {
                            Text(if (ok) "[PASS]" else "[TODO]", color = if (ok) TermEmerald else PacketOrange, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                            Spacer(Modifier.width(8.dp))
                            Column {
                                Text("${idx + 1}. ${step.instruction} (${step.points} pts)", color = TermText, fontSize = 12.sp)
                                if (!ok && step.hint.isNotBlank()) Text("Hint: ${step.hint}", color = TermMuted, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
                            }
                        }
                    }
                }
            }
            item {
                Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    quickSnippets.forEach { s ->
                        AssistChip(onClick = { cmdText = if (cmdText.isBlank()) s else "$cmdText\n$s" }, label = { Text(s, fontFamily = FontFamily.Monospace, fontSize = 10.sp) })
                    }
                }
            }
            item {
                OutlinedTextField(
                    value = cmdText,
                    onValueChange = { cmdText = it },
                    label = { Text("${container.cliEngine.currentPrompt()} CLI / YAML / HCL / Python", fontFamily = FontFamily.Monospace, fontSize = 11.sp) },
                    textStyle = LocalTextStyle.current.copy(fontFamily = FontFamily.Monospace, fontSize = 12.sp),
                    minLines = 3,
                    maxLines = 8,
                    modifier = Modifier.fillMaxWidth(),
                )
            }
            item {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    Button(
                        onClick = {
                            val res = container.cliEngine.executeBatch(cmdText, lab)
                            consoleLog = (consoleLog + "\n${res.prompt} $cmdText\n${res.output}\n").takeLast(4500)
                            matched = res.matchedSteps.toSet()
                            score = res.score
                            if (score > 0) {
                                container.repository.saveLabScore(lab.id, score)
                                refreshKey++
                            }
                            cmdText = ""
                        },
                        colors = ButtonDefaults.buttonColors(containerColor = TermEmerald, contentColor = TermBg),
                        modifier = Modifier.weight(1f),
                    ) { Text("Execute & Grade", fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold) }
                    OutlinedButton(onClick = { showSol = !showSol }) { Text(if (showSol) "Hide Sol" else "Solution") }
                }
            }
            item {
                Box(
                    Modifier.fillMaxWidth().heightIn(min = 120.dp, max = 220.dp)
                        .background(androidx.compose.ui.graphics.Color(0xFF06090F), RoundedCornerShape(8.dp))
                        .border(1.dp, CiscoCobalt.copy(alpha = 0.5f), RoundedCornerShape(8.dp))
                        .padding(10.dp),
                ) {
                    Text(consoleLog, color = TermEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp, lineHeight = 16.sp)
                }
            }
            if (showSol) {
                item {
                    Card(colors = CardDefaults.cardColors(containerColor = TermCard), modifier = Modifier.fillMaxWidth()) {
                        Column(Modifier.padding(12.dp)) {
                            Text("VERIFIED LAB CONFIGURATION", color = PacketOrange, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                            Spacer(Modifier.height(4.dp))
                            Text(lab.solutionMd, color = TermText, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                        }
                    }
                }
            }
        }
        return
    }

    Column(Modifier.fillMaxSize().background(TermBg).padding(horizontal = 14.dp, vertical = 10.dp)) {
        Text("MULTI-OS CLI & AUTOMATION LAB SIMULATOR (${labs.size} LABLETS)", color = TermEmerald, fontFamily = FontFamily.Monospace, fontSize = 12.sp, fontWeight = FontWeight.Bold)
        Text("IOS-XE • NX-OS • AI-Fabric • IOS-XR • ASA/FTD • WLC-9800 • Ansible • Terraform • RESTCONF", color = TermMuted, fontSize = 11.sp)
        Spacer(Modifier.height(8.dp))
        Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            FilterChip(selected = trackFilter == "ALL", onClick = { trackFilter = "ALL" }, label = { Text("All (${labs.size})") })
            domains.forEach { d -> FilterChip(selected = trackFilter == d.id, onClick = { trackFilter = d.id }, label = { Text(d.code, fontSize = 10.sp) }) }
        }
        Spacer(Modifier.height(8.dp))
        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            items(labs) { lab ->
                Card(colors = CardDefaults.cardColors(containerColor = TermSurface), modifier = Modifier.fillMaxWidth().clickable { activeLab = lab }, shape = RoundedCornerShape(10.dp)) {
                    Column(Modifier.padding(12.dp)) {
                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                            Text("${lab.osType} • ${lab.domainId} • ${lab.deviceName}", color = CiscoSky, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                            Text(if (lab.bestScore > 0) "BEST ${lab.bestScore}%" else "${lab.steps.size} STEPS", color = if (lab.bestScore >= 80) TermEmerald else PacketOrange, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                        }
                        Spacer(Modifier.height(4.dp))
                        Text(lab.title, color = TermText, fontWeight = FontWeight.SemiBold, fontSize = 14.sp)
                        Text(lab.scenarioMd, color = TermMuted, fontSize = 12.sp, maxLines = 2)
                    }
                }
            }
        }
    }
}
