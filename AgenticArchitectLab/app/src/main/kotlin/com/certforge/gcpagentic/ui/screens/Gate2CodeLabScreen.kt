package com.certforge.gcpagentic.ui.screens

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
import com.certforge.gcpagentic.di.AgenticContainer
import com.certforge.gcpagentic.engine.Gate2ValidationResult
import com.certforge.gcpagentic.engine.Gate2ValidatorEngine
import com.certforge.gcpagentic.model.Gate2LabItem
import com.certforge.gcpagentic.ui.theme.*

@Composable
fun Gate2CodeLabScreen(container: AgenticContainer) {
    val cs = MaterialTheme.colorScheme
    var refreshKey by remember { mutableIntStateOf(0) }
    val labs = remember(refreshKey) { container.repository.getGate2Labs() }
    var activeLab by remember { mutableStateOf<Gate2LabItem?>(null) }

    if (activeLab != null) {
        val lab = activeLab!!
        var codeText by remember(lab.id) { mutableStateOf(lab.starterCode) }
        var result by remember(lab.id) { mutableStateOf<Gate2ValidationResult?>(null) }
        var showSolution by remember(lab.id) { mutableStateOf(false) }

        LazyColumn(
            modifier = Modifier.fillMaxSize().background(cs.background).padding(horizontal = 14.dp),
            contentPadding = PaddingValues(vertical = 10.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp),
        ) {
            item {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                    OutlinedButton(onClick = { activeLab = null }) { Text("<- Gate-2 Labs") }
                    Text("${lab.validatorType} • ${lab.domainId}", color = cs.secondary, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                }
            }
            item {
                Card(colors = CardDefaults.cardColors(containerColor = cs.surface), modifier = Modifier.fillMaxWidth().border(1.dp, cs.primary.copy(alpha = 0.45f), RoundedCornerShape(10.dp))) {
                    Column(Modifier.padding(12.dp)) {
                        Text(lab.title, color = cs.primary, fontWeight = FontWeight.Bold, fontSize = 15.sp)
                        Spacer(Modifier.height(4.dp))
                        Text(lab.scenarioMd, color = cs.onSurface, fontSize = 13.sp)
                    }
                }
            }
            item {
                Text("RUBRIC REQUIREMENTS (${result?.passedStepIndices?.size ?: 0}/${lab.steps.size} PASSED)", color = cs.secondary, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                Spacer(Modifier.height(4.dp))
                Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    lab.steps.forEachIndexed { idx, step ->
                        val ok = result?.passedStepIndices?.contains(idx) == true
                        Row(
                            Modifier.fillMaxWidth()
                                .background(if (ok) CloudGreen.copy(alpha = 0.14f) else cs.surface, RoundedCornerShape(8.dp))
                                .border(1.dp, if (ok) CloudGreen else cs.surfaceVariant, RoundedCornerShape(8.dp))
                                .padding(8.dp),
                        ) {
                            Text(if (ok) "[PASS]" else "[TODO]", color = if (ok) CloudGreen else CloudAmber, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                            Spacer(Modifier.width(8.dp))
                            Column {
                                Text("${idx + 1}. ${step.instruction} (${step.points} pts)", color = cs.onSurface, fontSize = 12.sp)
                                if (!ok && step.hint.isNotBlank()) Text("Hint: ${step.hint}", color = cs.onSurfaceVariant, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
                            }
                        }
                    }
                }
            }
            item {
                OutlinedTextField(
                    value = codeText,
                    onValueChange = { codeText = it },
                    label = { Text("Offline Editor (${lab.validatorType})", fontFamily = FontFamily.Monospace, fontSize = 11.sp) },
                    textStyle = LocalTextStyle.current.copy(fontFamily = FontFamily.Monospace, fontSize = 12.sp),
                    minLines = 9,
                    maxLines = 18,
                    modifier = Modifier.fillMaxWidth(),
                )
            }
            item {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    Button(
                        onClick = {
                            val r = Gate2ValidatorEngine.validate(codeText, lab)
                            result = r
                            if (r.score > 0) {
                                container.repository.saveLabScore(lab.id, r.score)
                                refreshKey++
                            }
                        },
                        colors = ButtonDefaults.buttonColors(containerColor = CloudTeal, contentColor = androidx.compose.ui.graphics.Color(0xFF00201A)),
                        modifier = Modifier.weight(1f),
                    ) { Text("Run Offline AST/Schema Grader", fontWeight = FontWeight.Bold, fontSize = 12.sp) }
                    OutlinedButton(onClick = { showSolution = !showSolution }) {
                        Text(if (showSolution) "Hide Sol." else "Solution", fontSize = 12.sp)
                    }
                }
            }
            if (result != null) {
                val r = result!!
                item {
                    Card(
                        colors = CardDefaults.cardColors(containerColor = cs.surfaceVariant),
                        modifier = Modifier.fillMaxWidth().border(1.5.dp, if (r.score >= 80 && r.syntaxValid) CloudGreen else CloudAmber, RoundedCornerShape(10.dp)),
                    ) {
                        Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) {
                            Text("GRADE: ${r.score}/${r.maxScore} • ${r.syntaxMessage}", color = if (r.score >= 80 && r.syntaxValid) CloudGreen else CloudAmber, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                            r.diagnostics.forEach { d -> Text("• $d", color = cs.onSurface, fontSize = 11.sp) }
                        }
                    }
                }
            }
            if (showSolution) {
                item {
                    Column(Modifier.fillMaxWidth().background(androidx.compose.ui.graphics.Color(0xFF071326), RoundedCornerShape(10.dp)).padding(12.dp)) {
                        Text("REFERENCE GATE-2 SOLUTION", color = CloudTeal, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                        Spacer(Modifier.height(4.dp))
                        Text(lab.solutionMd, color = androidx.compose.ui.graphics.Color(0xFFE2F8F3), fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                    }
                }
            }
        }
        return
    }

    Column(Modifier.fillMaxSize().background(cs.background).padding(horizontal = 14.dp, vertical = 10.dp)) {
        Text("GATE-2 OFFLINE SKILLS LAB SIMULATOR (${labs.size} CHALLENGES)", color = cs.secondary, fontFamily = FontFamily.Monospace, fontSize = 12.sp, fontWeight = FontWeight.Bold)
        Text("Deterministic Python ADK AST, MCP/A2A JSON Schema, SKILL.md YAML & Model Armor Policy Grader", color = cs.onSurfaceVariant, fontSize = 12.sp)
        Spacer(Modifier.height(10.dp))
        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            items(labs) { lab ->
                Card(colors = CardDefaults.cardColors(containerColor = cs.surface), modifier = Modifier.fillMaxWidth().clickable { activeLab = lab }, shape = RoundedCornerShape(10.dp)) {
                    Column(Modifier.padding(12.dp)) {
                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                            Text("${lab.validatorType} • ${lab.domainId} • Diff ${lab.difficulty}/5", color = cs.secondary, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                            Text(if (lab.bestScore > 0) "BEST ${lab.bestScore}%" else "${lab.steps.size} CHECKS", color = if (lab.bestScore >= 80) CloudGreen else cs.primary, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                        }
                        Spacer(Modifier.height(4.dp))
                        Text(lab.title, color = cs.onSurface, fontWeight = FontWeight.SemiBold, fontSize = 14.sp)
                        Text(lab.scenarioMd, color = cs.onSurfaceVariant, fontSize = 12.sp, maxLines = 2)
                    }
                }
            }
        }
    }
}
