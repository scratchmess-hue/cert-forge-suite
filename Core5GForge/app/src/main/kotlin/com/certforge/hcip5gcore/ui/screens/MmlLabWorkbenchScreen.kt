package com.certforge.hcip5gcore.ui.screens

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
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.certforge.hcip5gcore.di.Core5GContainer
import com.certforge.hcip5gcore.model.LabItem
import com.certforge.hcip5gcore.ui.theme.*
import kotlinx.coroutines.delay

@Composable
fun MmlLabWorkbenchScreen(container: Core5GContainer) {
    var refreshKey by remember { mutableIntStateOf(0) }
    val labs = remember(refreshKey) { container.repository.getLabs() }
    var activeLab by remember { mutableStateOf<LabItem?>(null) }

    if (activeLab != null) {
        val lab = activeLab!!
        var cmdInput by remember(lab.id) { mutableStateOf("") }
        var terminalLog by remember(lab.id) { mutableStateOf("+++ Huawei 5GC MML Session Connected to ${lab.neType} +++\nType MML commands terminated by ';' (e.g., LST IPADDR;)\n") }
        var matchedSteps by remember(lab.id) { mutableStateOf<Set<Int>>(emptySet()) }
        var showSolution by remember(lab.id) { mutableStateOf(false) }
        var challengeMode by remember(lab.id) { mutableStateOf(lab.mode.equals("CHALLENGE", ignoreCase = true)) }
        var remainingSec by remember(lab.id) { mutableIntStateOf(lab.timeLimitMin * 60) }

        LaunchedEffect(lab.id) {
            container.mmlEngine.reset(lab.neType)
        }
        LaunchedEffect(lab.id, challengeMode) {
            while (challengeMode && remainingSec > 0) {
                delay(1000L)
                remainingSec--
            }
        }

        val currentScore = lab.steps.mapIndexed { i, s -> if (i in matchedSteps) s.points else 0 }.sum()
        val maxScore = lab.steps.sumOf { it.points }.coerceAtLeast(100)

        val quickTemplates = listOf(
            "ADD UPAREA:", "ADD PNFDNN:", "ADD PNFNS:", "ADD IPADDR:",
            "ADD DMPEER:", "ADD DMLKS:", "ADD DMLNK:", "ADD KI:", "LST ", "DSP ", "MOD ", "RMV ",
        )

        LazyColumn(
            modifier = Modifier.fillMaxSize().background(NocSlateBg).padding(horizontal = 14.dp),
            contentPadding = PaddingValues(vertical = 10.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp),
        ) {
            item {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween, verticalAlignment = Alignment.CenterVertically) {
                    OutlinedButton(onClick = { activeLab = null }) { Text("<- Labs") }
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalAlignment = Alignment.CenterVertically) {
                        Text("SCORE $currentScore/$maxScore", color = if (currentScore >= 80) SignalEmerald else SignalAmber, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                        if (challengeMode) {
                            Text("${remainingSec / 60}:${(remainingSec % 60).toString().padStart(2, '0')}", color = SignalCyan, fontFamily = FontFamily.Monospace, fontSize = 12.sp)
                        }
                    }
                }
            }
            item {
                Card(colors = CardDefaults.cardColors(containerColor = NocCard), modifier = Modifier.fillMaxWidth()) {
                    Column(Modifier.padding(12.dp)) {
                        Text("${lab.neType} • ${lab.title}", color = SignalCyan, fontWeight = FontWeight.Bold, fontSize = 15.sp)
                        Spacer(Modifier.height(4.dp))
                        Text(lab.scenarioMd, color = NocTextPrimary, fontSize = 13.sp)
                    }
                }
            }
            item {
                Text("RUBRIC TASKS (${matchedSteps.size}/${lab.steps.size} PASSED)", color = SignalAmber, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold)
                Spacer(Modifier.height(4.dp))
                Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    lab.steps.forEachIndexed { idx, step ->
                        val passed = idx in matchedSteps
                        Row(
                            modifier = Modifier
                                .fillMaxWidth()
                                .background(if (passed) SignalEmerald.copy(alpha = 0.14f) else NocSurface, RoundedCornerShape(8.dp))
                                .border(1.dp, if (passed) SignalEmerald else NocCard, RoundedCornerShape(8.dp))
                                .padding(8.dp),
                            verticalAlignment = Alignment.CenterVertically,
                        ) {
                            Text(if (passed) "[PASS]" else "[TODO]", color = if (passed) SignalEmerald else SignalAmber, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold)
                            Spacer(Modifier.width(8.dp))
                            Column(Modifier.weight(1f)) {
                                Text("${idx + 1}. ${step.instruction} (${step.points} pts)", color = NocTextPrimary, fontSize = 12.sp)
                                if (!challengeMode && !passed && step.hint.isNotBlank()) {
                                    Text("Hint: ${step.hint}", color = NocTextMuted, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                                }
                            }
                        }
                    }
                }
            }
            item {
                Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    quickTemplates.forEach { tpl ->
                        AssistChip(onClick = { cmdInput = tpl }, label = { Text(tpl, fontFamily = FontFamily.Monospace, fontSize = 11.sp) })
                    }
                }
            }
            item {
                Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    OutlinedTextField(
                        value = cmdInput,
                        onValueChange = { cmdInput = it },
                        label = { Text("${lab.neType}> Enter Huawei MML Command", fontFamily = FontFamily.Monospace, fontSize = 11.sp) },
                        modifier = Modifier.weight(1f),
                        singleLine = true,
                    )
                    Button(
                        onClick = {
                            val res = container.mmlEngine.execute(cmdInput, lab.neType, lab)
                            terminalLog = (terminalLog + "\n> $cmdInput\n" + res.output + "\n").takeLast(4500)
                            matchedSteps = res.matchedStepIndices.toSet()
                            val sc = container.mmlEngine.computeScore(lab)
                            if (sc > 0) {
                                container.repository.saveLabScore(lab.id, sc)
                                refreshKey++
                            }
                            cmdInput = ""
                        },
                        colors = ButtonDefaults.buttonColors(containerColor = SignalCyan, contentColor = NocSlateBg),
                    ) { Text("RUN", fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold) }
                }
            }
            item {
                Box(
                    modifier = Modifier
                        .fillMaxWidth()
                        .heightIn(min = 140.dp, max = 260.dp)
                        .background(androidx.compose.ui.graphics.Color(0xFF060A12), RoundedCornerShape(8.dp))
                        .border(1.dp, SignalCyan.copy(alpha = 0.3f), RoundedCornerShape(8.dp))
                        .padding(10.dp),
                ) {
                    Text(terminalLog, color = SignalEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp, lineHeight = 16.sp)
                }
            }
            item {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    OutlinedButton(onClick = { challengeMode = !challengeMode }, modifier = Modifier.weight(1f)) {
                        Text(if (challengeMode) "Switch to Guided" else "Timed Challenge", fontSize = 12.sp)
                    }
                    OutlinedButton(onClick = { showSolution = !showSolution }, modifier = Modifier.weight(1f)) {
                        Text(if (showSolution) "Hide Solution" else "Verified MML Solution", fontSize = 12.sp)
                    }
                }
            }
            if (showSolution) {
                item {
                    Card(colors = CardDefaults.cardColors(containerColor = NocCard), modifier = Modifier.fillMaxWidth()) {
                        Column(Modifier.padding(12.dp)) {
                            Text("OFFICIAL COMMISSIONING SOLUTION", color = SignalAmber, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                            Spacer(Modifier.height(4.dp))
                            Text(lab.solutionMd, color = NocTextPrimary, fontFamily = FontFamily.Monospace, fontSize = 12.sp)
                        }
                    }
                }
            }
        }
        return
    }

    Column(Modifier.fillMaxSize().background(NocSlateBg).padding(horizontal = 14.dp, vertical = 10.dp)) {
        Text("HUAWEI 5GC MML LAB WORKBENCH (${labs.size} GRADED LABS)", color = SignalCyan, fontFamily = FontFamily.Monospace, fontSize = 12.sp, fontWeight = FontWeight.Bold)
        Spacer(Modifier.height(6.dp))
        Text("Deterministic UNC / UDG / UDM / UPCF / SPS MML Parser & Fault Simulator", color = NocTextMuted, fontSize = 12.sp)
        Spacer(Modifier.height(10.dp))
        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            items(labs) { lab ->
                Card(
                    colors = CardDefaults.cardColors(containerColor = NocSurface),
                    modifier = Modifier.fillMaxWidth().clickable { activeLab = lab },
                    shape = RoundedCornerShape(10.dp),
                ) {
                    Column(Modifier.padding(12.dp)) {
                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                            Text("${lab.neType} • ${lab.domainId} • Diff ${lab.difficulty}/5", color = SignalAmber, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                            Text(
                                if (lab.bestScore > 0) "BEST: ${lab.bestScore}%" else "${lab.steps.size} STEPS",
                                color = if (lab.bestScore >= 80) SignalEmerald else SignalCyan,
                                fontFamily = FontFamily.Monospace,
                                fontWeight = FontWeight.Bold,
                                fontSize = 11.sp,
                            )
                        }
                        Spacer(Modifier.height(4.dp))
                        Text(lab.title, color = NocTextPrimary, fontWeight = FontWeight.SemiBold, fontSize = 14.sp)
                        Spacer(Modifier.height(2.dp))
                        Text(lab.scenarioMd, color = NocTextMuted, fontSize = 12.sp, maxLines = 2)
                    }
                }
            }
        }
    }
}
