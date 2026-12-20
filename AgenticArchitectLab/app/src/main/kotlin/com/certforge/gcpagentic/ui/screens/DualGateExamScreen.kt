package com.certforge.gcpagentic.ui.screens

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.certforge.gcpagentic.di.AgenticContainer
import com.certforge.gcpagentic.model.QuestionItem
import com.certforge.gcpagentic.ui.theme.*
import kotlinx.coroutines.delay

enum class AgenticExamMode { STUDY, GATE1_120M, PUNISHER }

@Composable
fun DualGateExamScreen(container: AgenticContainer, initialMode: AgenticExamMode = AgenticExamMode.STUDY) {
    val cs = MaterialTheme.colorScheme
    var mode by remember { mutableStateOf(initialMode) }
    var questions by remember { mutableStateOf<List<QuestionItem>>(emptyList()) }
    var idx by remember { mutableIntStateOf(0) }
    var selected by remember { mutableStateOf<Set<Int>>(emptySet()) }
    var revealed by remember { mutableStateOf(false) }
    var correctCnt by remember { mutableIntStateOf(0) }
    var answeredCnt by remember { mutableIntStateOf(0) }
    var secondsLeft by remember { mutableIntStateOf(120 * 60) }
    var finished by remember { mutableStateOf(false) }
    var toast by remember { mutableStateOf("") }

    fun load(m: AgenticExamMode) {
        mode = m
        questions = when (m) {
            AgenticExamMode.GATE1_120M -> container.repository.getQuestions(limit = 200).shuffled().take(55)
            AgenticExamMode.PUNISHER -> container.repository.getPunisherQuestions(40)
            AgenticExamMode.STUDY -> container.repository.getQuestions(limit = 200)
        }
        idx = 0; selected = emptySet(); revealed = false; correctCnt = 0; answeredCnt = 0; secondsLeft = 120 * 60; finished = false; toast = ""
    }

    LaunchedEffect(initialMode) { load(initialMode) }
    LaunchedEffect(mode, finished) {
        while (mode == AgenticExamMode.GATE1_120M && !finished && secondsLeft > 0) {
            delay(1000L); secondsLeft--
        }
    }

    Column(Modifier.fillMaxSize().background(cs.background).padding(horizontal = 14.dp, vertical = 10.dp)) {
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            FilterChip(selected = mode == AgenticExamMode.STUDY, onClick = { load(AgenticExamMode.STUDY) }, label = { Text("Study", fontSize = 11.sp) })
            FilterChip(selected = mode == AgenticExamMode.GATE1_120M, onClick = { load(AgenticExamMode.GATE1_120M) }, label = { Text("Gate-1 120m", fontSize = 11.sp) })
            FilterChip(selected = mode == AgenticExamMode.PUNISHER, onClick = { load(AgenticExamMode.PUNISHER) }, label = { Text("Punisher 95%", fontSize = 11.sp) })
        }
        Spacer(Modifier.height(8.dp))
        if (questions.isEmpty()) {
            Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) { Text("All Punisher items mastered (>=95%)!", color = CloudGreen, fontWeight = FontWeight.Bold) }
            return
        }
        if (finished) {
            val pct = if (answeredCnt == 0) 0 else ((correctCnt * 100.0) / answeredCnt).toInt()
            Card(colors = CardDefaults.cardColors(containerColor = cs.surface), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(16.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                    Text(if (pct >= 70) "GATE 1 PASS ($pct%)" else "BELOW 70% GATE 1 THRESHOLD ($pct%)", color = if (pct >= 70) CloudGreen else CloudRed, fontWeight = FontWeight.Bold, fontSize = 17.sp)
                    Text("$correctCnt / $answeredCnt verified correct", color = cs.onSurfaceVariant)
                    Spacer(Modifier.height(10.dp))
                    Button(onClick = { load(AgenticExamMode.PUNISHER) }) { Text("Drill Missed Items in Punisher") }
                }
            }
            return
        }

        val q = questions[idx.coerceIn(0, questions.lastIndex)]
        val isMulti = q.correctIndices.size > 1 || q.itemType == "MULTI_SELECT"

        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
            Text("Q ${idx + 1}/${questions.size} • ${q.domainId} • ${q.itemType} • ${q.provenance}", color = cs.secondary, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
            Text(if (mode == AgenticExamMode.GATE1_120M) "${secondsLeft / 60}m ${secondsLeft % 60}s" else "Acc: $correctCnt/$answeredCnt", color = cs.primary, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
        }
        Spacer(Modifier.height(6.dp))

        LazyColumn(modifier = Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            item {
                Card(colors = CardDefaults.cardColors(containerColor = cs.surface), modifier = Modifier.fillMaxWidth()) {
                    Text(q.stem, color = cs.onSurface, fontSize = 14.sp, lineHeight = 20.sp, modifier = Modifier.padding(12.dp))
                }
            }
            items(q.options.size) { oi ->
                val isSel = oi in selected
                val isCor = oi in q.correctIndices
                val border = when {
                    revealed && isCor -> CloudGreen
                    revealed && isSel && !isCor -> CloudRed
                    isSel -> cs.primary
                    else -> cs.surfaceVariant
                }
                Row(
                    Modifier.fillMaxWidth()
                        .background(if (isSel) cs.surfaceVariant else cs.surface, RoundedCornerShape(10.dp))
                        .border(1.5.dp, border, RoundedCornerShape(10.dp))
                        .clickable(enabled = !revealed) { selected = if (isMulti) { if (isSel) selected - oi else selected + oi } else setOf(oi) }
                        .padding(12.dp),
                ) {
                    Text("${'A' + oi}. ", color = border, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold)
                    Text(q.options[oi], color = cs.onSurface, fontSize = 13.sp)
                }
            }

            if (revealed) {
                val ok = selected == q.correctIndices.toSet()
                item {
                    Card(colors = CardDefaults.cardColors(containerColor = cs.surface), modifier = Modifier.fillMaxWidth().border(1.dp, if (ok) CloudGreen else CloudAmber, RoundedCornerShape(12.dp))) {
                        Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            Text(if (ok) "VERIFIED ARCHITECTURAL ANSWER" else "FORENSIC BREAKDOWN", color = if (ok) CloudGreen else CloudRed, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                            if (q.communityKeyCorrected || q.communityTrapWarning.isNotBlank()) {
                                Column(Modifier.fillMaxWidth().background(CloudAmber.copy(alpha = 0.14f), RoundedCornerShape(8.dp)).border(1.dp, CloudAmber, RoundedCornerShape(8.dp)).padding(10.dp)) {
                                    Text("COMMON ARCHITECTURE TRAP WARNING", color = CloudAmber, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                                    Text(q.communityTrapWarning, color = cs.onSurface, fontSize = 12.sp)
                                }
                            }
                            Text(q.explanationRight, color = cs.onSurface, fontSize = 13.sp)
                            q.options.indices.forEach { oi ->
                                val tag = if (oi in q.correctIndices) "[RIGHT]" else "[WRONG]"
                                Text("$tag ${'A' + oi}: ${q.distractorAnalysis[oi] ?: ""}", color = if (oi in q.correctIndices) CloudGreen else cs.onSurfaceVariant, fontSize = 12.sp)
                            }
                            Text("Official Reference: ${q.officialCitation}", color = cs.secondary, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                                OutlinedButton(onClick = { container.repository.saveQuestionToCramVault(q); toast = "Saved to Cram Vault" }, modifier = Modifier.weight(1f)) { Text("Save to Cram", fontSize = 11.sp) }
                                OutlinedButton(onClick = { container.repository.generateFlashcardFromQuestion(q); toast = "Flashcard generated" }, modifier = Modifier.weight(1f)) { Text("+ Flashcard", fontSize = 11.sp) }
                            }
                            if (toast.isNotBlank()) Text(toast, color = CloudGreen, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                        }
                    }
                }
            }
        }

        Spacer(Modifier.height(8.dp))
        if (!revealed) {
            Button(
                onClick = {
                    if (selected.isNotEmpty()) {
                        val ok = selected == q.correctIndices.toSet()
                        answeredCnt++; if (ok) correctCnt++
                        container.repository.recordQuestionAttempt(q.id, ok)
                        revealed = true
                    }
                },
                enabled = selected.isNotEmpty(),
                modifier = Modifier.fillMaxWidth(),
            ) { Text("Submit & Audit", fontWeight = FontWeight.Bold) }
        } else {
            Button(
                onClick = { toast = ""; if (idx + 1 >= questions.size) finished = true else { idx++; selected = emptySet(); revealed = false } },
                colors = ButtonDefaults.buttonColors(containerColor = CloudTeal, contentColor = androidx.compose.ui.graphics.Color(0xFF00201A)),
                modifier = Modifier.fillMaxWidth(),
            ) { Text(if (idx + 1 >= questions.size) "Complete Gate-1 Run" else "Next Question ->", fontWeight = FontWeight.Bold) }
        }
    }
}
