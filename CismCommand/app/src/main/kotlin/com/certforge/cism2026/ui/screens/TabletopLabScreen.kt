package com.certforge.cism2026.ui.screens

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.certforge.cism2026.di.CismContainer
import com.certforge.cism2026.model.TabletopLabItem
import com.certforge.cism2026.ui.theme.*

@Composable
fun TabletopLabScreen(container: CismContainer) {
    var refreshKey by remember { mutableIntStateOf(0) }
    val labs = remember(refreshKey) { container.repository.getTabletopLabs() }
    var activeLab by remember { mutableStateOf<TabletopLabItem?>(null) }

    if (activeLab != null) {
        val lab = activeLab!!
        var stepIdx by remember(lab.id) { mutableIntStateOf(0) }
        var selectedChoice by remember(lab.id, stepIdx) { mutableIntStateOf(-1) }
        var stepLocked by remember(lab.id, stepIdx) { mutableStateOf(false) }
        var totalScore by remember(lab.id) { mutableIntStateOf(0) }
        var boardConfidence by remember(lab.id) { mutableIntStateOf(70) }
        var finished by remember(lab.id) { mutableStateOf(false) }

        LazyColumn(
            modifier = Modifier.fillMaxSize().background(ExecCharcoal).padding(horizontal = 14.dp),
            contentPadding = PaddingValues(vertical = 12.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp),
        ) {
            item {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                    OutlinedButton(onClick = { activeLab = null }) { Text("<- Tabletops") }
                    Text("BOARD CONFIDENCE: $boardConfidence% | SCORE: $totalScore", color = ExecGold, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold)
                }
            }
            item {
                Card(colors = CardDefaults.cardColors(containerColor = ExecCard), modifier = Modifier.fillMaxWidth().border(1.dp, ExecGold.copy(alpha = 0.5f), RoundedCornerShape(12.dp))) {
                    Column(Modifier.padding(12.dp)) {
                        Text("${lab.domainId} • EXECUTIVE CRISIS BRIEF", color = ExecGold, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold)
                        Text(lab.title, color = ExecIvory, fontFamily = FontFamily.Serif, fontWeight = FontWeight.Bold, fontSize = 17.sp)
                        Spacer(Modifier.height(6.dp))
                        Text(lab.scenarioMd, color = ExecIvory, fontSize = 13.sp, lineHeight = 19.sp)
                    }
                }
            }

            if (finished || lab.steps.isEmpty()) {
                item {
                    Card(colors = CardDefaults.cardColors(containerColor = ExecNavy), modifier = Modifier.fillMaxWidth()) {
                        Column(Modifier.padding(14.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            Text("TABLETOP DEBRIEF COMPLETE — SCORE $totalScore/100", color = if (totalScore >= 70) ExecEmerald else ExecCrimson, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 14.sp)
                            Text(lab.solutionMd, color = ExecIvory, fontSize = 13.sp, lineHeight = 19.sp)
                            Button(
                                onClick = { activeLab = null },
                                colors = ButtonDefaults.buttonColors(containerColor = ExecGold, contentColor = ExecCharcoal),
                            ) { Text("Return to Tabletop Roster") }
                        }
                    }
                }
            } else {
                val step = lab.steps[stepIdx.coerceIn(0, lab.steps.lastIndex)]
                item {
                    Text("DECISION GATE ${stepIdx + 1} OF ${lab.steps.size} (${step.points} pts)", color = ExecSoftGold, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                    Spacer(Modifier.height(4.dp))
                    Text(step.instruction, color = ExecIvory, fontSize = 14.sp, fontWeight = FontWeight.SemiBold)
                }

                items(step.choices.size) { ci ->
                    val ch = step.choices[ci]
                    val isSel = selectedChoice == ci
                    val isBest = ci == step.bestChoice
                    val border = when {
                        stepLocked && isBest -> ExecEmerald
                        stepLocked && isSel && !isBest -> ExecCrimson
                        isSel -> ExecGold
                        else -> ExecCard
                    }
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .background(if (isSel) ExecCard else ExecNavy, RoundedCornerShape(10.dp))
                            .border(1.5.dp, border, RoundedCornerShape(10.dp))
                            .clickable(enabled = !stepLocked) { selectedChoice = ci }
                            .padding(12.dp),
                    ) {
                        Text("${'A' + ci}. ", color = border, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold)
                        Text(ch, color = ExecIvory, fontSize = 13.sp)
                    }
                }

                if (stepLocked) {
                    val ok = selectedChoice == step.bestChoice
                    item {
                        Card(colors = CardDefaults.cardColors(containerColor = ExecCard), modifier = Modifier.fillMaxWidth().border(1.dp, if (ok) ExecEmerald else ExecCrimson, RoundedCornerShape(10.dp))) {
                            Column(Modifier.padding(12.dp)) {
                                Text(if (ok) "EXECUTIVE ALIGNMENT CONFIRMED (+${step.points} pts)" else "SUBOPTIMAL / TECHNICIAN TRAP", color = if (ok) ExecEmerald else ExecCrimson, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                                Spacer(Modifier.height(4.dp))
                                Text(step.rationale.ifBlank { step.hint }, color = ExecIvory, fontSize = 13.sp)
                            }
                        }
                    }
                }

                item {
                    if (!stepLocked) {
                        Button(
                            onClick = {
                                if (selectedChoice >= 0) {
                                    stepLocked = true
                                    if (selectedChoice == step.bestChoice) {
                                        totalScore = (totalScore + step.points).coerceAtMost(100)
                                        boardConfidence = (boardConfidence + 10).coerceAtMost(100)
                                    } else {
                                        boardConfidence = (boardConfidence - 15).coerceAtLeast(15)
                                    }
                                }
                            },
                            enabled = selectedChoice >= 0,
                            colors = ButtonDefaults.buttonColors(containerColor = ExecGold, contentColor = ExecCharcoal),
                            modifier = Modifier.fillMaxWidth(),
                        ) { Text("Commit Executive Decision", fontWeight = FontWeight.Bold) }
                    } else {
                        Button(
                            onClick = {
                                if (stepIdx + 1 >= lab.steps.size) {
                                    container.repository.saveLabScore(lab.id, totalScore)
                                    refreshKey++
                                    finished = true
                                } else {
                                    stepIdx++
                                    selectedChoice = -1
                                    stepLocked = false
                                }
                            },
                            colors = ButtonDefaults.buttonColors(containerColor = ExecEmerald, contentColor = ExecCharcoal),
                            modifier = Modifier.fillMaxWidth(),
                        ) { Text(if (stepIdx + 1 >= lab.steps.size) "Complete Tabletop & Record Score" else "Advance to Next Crisis Gate ->", fontWeight = FontWeight.Bold) }
                    }
                }
            }
        }
        return
    }

    Column(Modifier.fillMaxSize().background(ExecCharcoal).padding(horizontal = 14.dp, vertical = 10.dp)) {
        Text("EXECUTIVE TABLETOP WAR-GAMES (${labs.size} SCENARIOS)", color = ExecGold, fontFamily = FontFamily.Monospace, fontSize = 12.sp, fontWeight = FontWeight.Bold)
        Text("Branching Crisis & Governance Simulations Graded Strictly on ISACA Sequencing", color = ExecMuted, fontSize = 12.sp)
        Spacer(Modifier.height(10.dp))
        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            items(labs) { lab ->
                Card(
                    colors = CardDefaults.cardColors(containerColor = ExecNavy),
                    modifier = Modifier.fillMaxWidth().clickable { activeLab = lab },
                    shape = RoundedCornerShape(10.dp),
                ) {
                    Column(Modifier.padding(12.dp)) {
                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                            Text("${lab.domainId} • ${lab.steps.size} Gates • Diff ${lab.difficulty}/5", color = ExecGold, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                            Text(
                                if (lab.bestScore > 0) "BEST ${lab.bestScore}%" else "READY",
                                color = if (lab.bestScore >= 70) ExecEmerald else ExecSoftGold,
                                fontFamily = FontFamily.Monospace,
                                fontWeight = FontWeight.Bold,
                                fontSize = 11.sp,
                            )
                        }
                        Spacer(Modifier.height(4.dp))
                        Text(lab.title, color = ExecIvory, fontFamily = FontFamily.Serif, fontWeight = FontWeight.Bold, fontSize = 15.sp)
                        Text(lab.scenarioMd, color = ExecMuted, fontSize = 12.sp, maxLines = 2)
                    }
                }
            }
        }
    }
}
