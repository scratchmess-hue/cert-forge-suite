package com.certforge.cism2026.ui.screens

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
import com.certforge.cism2026.di.CismContainer
import com.certforge.cism2026.engine.IsacaMindsetEngine
import com.certforge.cism2026.model.QuestionItem
import com.certforge.cism2026.ui.theme.*
import kotlinx.coroutines.delay

enum class CismExamMode { STUDY, MOCK_240M, PUNISHER }

@Composable
fun CismExamScreen(container: CismContainer, initialMode: CismExamMode = CismExamMode.STUDY) {
    var mode by remember { mutableStateOf(initialMode) }
    var questions by remember { mutableStateOf<List<QuestionItem>>(emptyList()) }
    var idx by remember { mutableIntStateOf(0) }
    var selected by remember { mutableStateOf<Set<Int>>(emptySet()) }
    var revealed by remember { mutableStateOf(false) }
    var correctCnt by remember { mutableIntStateOf(0) }
    var answeredCnt by remember { mutableIntStateOf(0) }
    var secondsLeft by remember { mutableIntStateOf(240 * 60) }
    var finished by remember { mutableStateOf(false) }
    var showMindsetBanner by remember { mutableStateOf(true) }
    var toast by remember { mutableStateOf("") }

    fun load(m: CismExamMode) {
        mode = m
        questions = when (m) {
            CismExamMode.MOCK_240M -> container.repository.getQuestions(limit = 200).shuffled().take(150)
            CismExamMode.PUNISHER -> container.repository.getPunisherQuestions(45)
            CismExamMode.STUDY -> container.repository.getQuestions(limit = 200)
        }
        idx = 0; selected = emptySet(); revealed = false
        correctCnt = 0; answeredCnt = 0; secondsLeft = 240 * 60; finished = false; toast = ""
    }

    LaunchedEffect(initialMode) { load(initialMode) }
    LaunchedEffect(mode, finished) {
        while (mode == CismExamMode.MOCK_240M && !finished && secondsLeft > 0) {
            delay(1000L)
            secondsLeft--
        }
    }

    Column(Modifier.fillMaxSize().background(ExecCharcoal).padding(horizontal = 14.dp, vertical = 10.dp)) {
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            FilterChip(selected = mode == CismExamMode.STUDY, onClick = { load(CismExamMode.STUDY) }, label = { Text("Study", fontSize = 11.sp) })
            FilterChip(selected = mode == CismExamMode.MOCK_240M, onClick = { load(CismExamMode.MOCK_240M) }, label = { Text("240m Mock", fontSize = 11.sp) })
            FilterChip(selected = mode == CismExamMode.PUNISHER, onClick = { load(CismExamMode.PUNISHER) }, label = { Text("Punisher", fontSize = 11.sp) })
            FilterChip(selected = showMindsetBanner, onClick = { showMindsetBanner = !showMindsetBanner }, label = { Text("Triggers", fontSize = 11.sp) })
        }

        Spacer(Modifier.height(8.dp))
        if (questions.isEmpty()) {
            Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                Text("All CISM Punisher items mastered (>=95%)!", color = ExecEmerald, fontWeight = FontWeight.Bold)
            }
            return
        }

        if (finished) {
            val scaled = IsacaMindsetEngine.computeScaledScore(correctCnt, answeredCnt)
            val passed = scaled >= 450
            Card(colors = CardDefaults.cardColors(containerColor = ExecCard), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(16.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                    Text(if (passed) "CISM SCALED PASS (>=450)" else "BELOW 450 SCALED PASS", color = if (passed) ExecEmerald else ExecCrimson, fontFamily = FontFamily.Serif, fontWeight = FontWeight.Bold, fontSize = 18.sp)
                    Spacer(Modifier.height(6.dp))
                    Text("ISACA Scaled Score: $scaled / 800  ($correctCnt / $answeredCnt)", color = ExecGold, fontFamily = FontFamily.Monospace, fontSize = 15.sp, fontWeight = FontWeight.Bold)
                    Spacer(Modifier.height(12.dp))
                    Button(onClick = { load(CismExamMode.PUNISHER) }, colors = ButtonDefaults.buttonColors(containerColor = ExecGold, contentColor = ExecCharcoal)) {
                        Text("Punish Weakest Domains")
                    }
                }
            }
            return
        }

        val q = questions[idx.coerceIn(0, questions.lastIndex)]
        val qualifiers = remember(q.id) { IsacaMindsetEngine.detectQualifiers(q.stem) }
        val isMulti = q.correctIndices.size > 1 || q.itemType == "MULTI_SELECT"

        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
            Text("Q ${idx + 1}/${questions.size} • ${q.domainId} • ${q.itemType} • ${q.provenance}", color = ExecGold, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
            if (mode == CismExamMode.MOCK_240M) {
                Text("${secondsLeft / 60}m ${(secondsLeft % 60)}s", color = ExecSoftGold, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold)
            } else {
                Text("Scaled Est: ${IsacaMindsetEngine.computeScaledScore(correctCnt, answeredCnt.coerceAtLeast(1))}", color = ExecEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
            }
        }
        Spacer(Modifier.height(6.dp))

        LazyColumn(modifier = Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            if (showMindsetBanner && qualifiers.isNotEmpty()) {
                item {
                    Column(
                        modifier = Modifier
                            .fillMaxWidth()
                            .background(ExecGold.copy(alpha = 0.14f), RoundedCornerShape(10.dp))
                            .border(1.dp, ExecGold, RoundedCornerShape(10.dp))
                            .padding(10.dp),
                    ) {
                        Text("ISACA QUALIFIER TRIGGER: ${qualifiers.joinToString(" | ") { it.keyword }}", color = ExecGold, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                        Text(qualifiers.first().ruleGuidance, color = ExecIvory, fontSize = 12.sp)
                    }
                }
            }
            item {
                Card(colors = CardDefaults.cardColors(containerColor = ExecCard), modifier = Modifier.fillMaxWidth()) {
                    Text(q.stem, color = ExecIvory, fontSize = 14.sp, lineHeight = 21.sp, modifier = Modifier.padding(12.dp))
                }
            }
            items(q.options.size) { oi ->
                val isSel = oi in selected
                val isCor = oi in q.correctIndices
                val border = when {
                    revealed && isCor -> ExecEmerald
                    revealed && isSel && !isCor -> ExecCrimson
                    isSel -> ExecGold
                    else -> ExecCard
                }
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .background(if (isSel) ExecCard else ExecNavy, RoundedCornerShape(10.dp))
                        .border(1.5.dp, border, RoundedCornerShape(10.dp))
                        .clickable(enabled = !revealed) {
                            selected = if (isMulti) { if (isSel) selected - oi else selected + oi } else setOf(oi)
                        }
                        .padding(12.dp),
                ) {
                    Text("${'A' + oi}. ", color = border, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold)
                    Text(q.options[oi], color = ExecIvory, fontSize = 13.sp)
                }
            }

            if (revealed) {
                val ok = selected == q.correctIndices.toSet()
                item {
                    Card(colors = CardDefaults.cardColors(containerColor = ExecCard), modifier = Modifier.fillMaxWidth().border(1.dp, if (ok) ExecEmerald else ExecGold, RoundedCornerShape(12.dp))) {
                        Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            Text(if (ok) "VERIFIED EXECUTIVE ANSWER" else "FORENSIC ISACA AUDIT", color = if (ok) ExecEmerald else ExecCrimson, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                            if (q.communityKeyCorrected || q.communityTrapWarning.isNotBlank()) {
                                Column(Modifier.fillMaxWidth().background(ExecCrimson.copy(alpha = 0.14f), RoundedCornerShape(8.dp)).border(1.dp, ExecCrimson, RoundedCornerShape(8.dp)).padding(10.dp)) {
                                    Text("COMMUNITY / TECHNICIAN TRAP WARNING", color = ExecCrimson, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                                    Text(q.communityTrapWarning, color = ExecIvory, fontSize = 12.sp)
                                }
                            }
                            Text(q.explanationRight, color = ExecIvory, fontSize = 13.sp, lineHeight = 19.sp)
                            Text("Distractor Elimination:", color = ExecGold, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                            q.options.indices.forEach { oi ->
                                val tag = if (oi in q.correctIndices) "[RIGHT]" else "[TRAP]"
                                Text("$tag ${'A' + oi}: ${q.distractorAnalysis[oi] ?: ""}", color = if (oi in q.correctIndices) ExecEmerald else ExecMuted, fontSize = 12.sp)
                            }
                            Text("Citation: ${q.officialCitation}", color = ExecSoftGold, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                                OutlinedButton(onClick = { container.repository.saveQuestionToCramVault(q); toast = "Saved to Cram Vault" }, modifier = Modifier.weight(1f)) { Text("Save to Cram", fontSize = 11.sp) }
                                OutlinedButton(onClick = { container.repository.generateFlashcardFromQuestion(q); toast = "Flashcard created" }, modifier = Modifier.weight(1f)) { Text("+ Flashcard", fontSize = 11.sp) }
                            }
                            if (toast.isNotBlank()) Text(toast, color = ExecEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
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
                colors = ButtonDefaults.buttonColors(containerColor = ExecGold, contentColor = ExecCharcoal),
                modifier = Modifier.fillMaxWidth(),
            ) { Text("Verify Executive Choice", fontWeight = FontWeight.Bold) }
        } else {
            Button(
                onClick = {
                    toast = ""
                    if (idx + 1 >= questions.size) finished = true else { idx++; selected = emptySet(); revealed = false }
                },
                colors = ButtonDefaults.buttonColors(containerColor = ExecEmerald, contentColor = ExecCharcoal),
                modifier = Modifier.fillMaxWidth(),
            ) { Text(if (idx + 1 >= questions.size) "Finalize Scaled Score" else "Next Question ->", fontWeight = FontWeight.Bold) }
        }
    }
}
