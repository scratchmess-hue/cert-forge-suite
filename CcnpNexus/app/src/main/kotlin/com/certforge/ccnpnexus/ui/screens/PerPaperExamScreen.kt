package com.certforge.ccnpnexus.ui.screens

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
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
import com.certforge.ccnpnexus.di.CcnpContainer
import com.certforge.ccnpnexus.model.QuestionItem
import com.certforge.ccnpnexus.ui.theme.*
import kotlinx.coroutines.delay

enum class CcnpExamMode { STUDY, PAPER_MOCK, PUNISHER }

@Composable
fun PerPaperExamScreen(
    container: CcnpContainer,
    initialTrack: String = "ALL",
    initialMode: CcnpExamMode = CcnpExamMode.STUDY,
) {
    val domains = remember { container.repository.getDomains() }
    val papers = remember { listOf("ALL") + container.repository.getPaperCodes() }
    var selectedTrack by remember { mutableStateOf(initialTrack) }
    var selectedPaper by remember { mutableStateOf("ALL") }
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

    fun load(m: CcnpExamMode, trk: String, pap: String) {
        mode = m
        selectedTrack = trk
        selectedPaper = pap
        val isConcentration = pap.startsWith("300-")
        secondsLeft = if (isConcentration) 90 * 60 else 120 * 60
        questions = when (m) {
            CcnpExamMode.PUNISHER -> container.repository.getPunisherQuestions(50)
            CcnpExamMode.PAPER_MOCK -> container.repository.getQuestions(trk, pap, 250).shuffled().take(100)
            CcnpExamMode.STUDY -> container.repository.getQuestions(trk, pap, 250)
        }
        idx = 0; selected = emptySet(); revealed = false; correctCnt = 0; answeredCnt = 0; finished = false; toast = ""
    }

    LaunchedEffect(initialTrack, initialMode) { load(initialMode, initialTrack, "ALL") }
    LaunchedEffect(mode, finished) {
        while (mode == CcnpExamMode.PAPER_MOCK && !finished && secondsLeft > 0) {
            delay(1000L); secondsLeft--
        }
    }

    Column(Modifier.fillMaxSize().background(TermBg).padding(horizontal = 14.dp, vertical = 10.dp)) {
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            FilterChip(selected = mode == CcnpExamMode.STUDY, onClick = { load(CcnpExamMode.STUDY, selectedTrack, selectedPaper) }, label = { Text("Study", fontSize = 11.sp) })
            FilterChip(selected = mode == CcnpExamMode.PAPER_MOCK, onClick = { load(CcnpExamMode.PAPER_MOCK, selectedTrack, selectedPaper) }, label = { Text(if (selectedPaper.startsWith("300-")) "90m Conc." else "120m Core", fontSize = 11.sp) })
            FilterChip(selected = mode == CcnpExamMode.PUNISHER, onClick = { load(CcnpExamMode.PUNISHER, selectedTrack, selectedPaper) }, label = { Text("Punisher 95%", fontSize = 11.sp) })
        }
        Spacer(Modifier.height(6.dp))
        Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            FilterChip(selected = selectedTrack == "ALL" && selectedPaper == "ALL", onClick = { load(mode, "ALL", "ALL") }, label = { Text("All 8 Tracks", fontSize = 10.sp) })
            domains.forEach { d ->
                FilterChip(selected = selectedTrack == d.id && selectedPaper == "ALL", onClick = { load(mode, d.id, "ALL") }, label = { Text(d.code, fontSize = 10.sp) })
            }
            papers.drop(1).take(16).forEach { p ->
                FilterChip(selected = selectedPaper == p, onClick = { load(mode, "ALL", p) }, label = { Text(p, fontFamily = FontFamily.Monospace, fontSize = 10.sp) })
            }
        }
        Spacer(Modifier.height(8.dp))

        if (questions.isEmpty()) {
            Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                Text("No matching items or all Punisher items mastered (>=95%)!", color = TermEmerald, fontWeight = FontWeight.Bold)
            }
            return
        }

        if (finished) {
            val scaled = container.cliEngine.computeCiscoScaledScore(correctCnt, answeredCnt)
            val pass = scaled >= 825
            Card(colors = CardDefaults.cardColors(containerColor = TermCard), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(16.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                    Text(if (pass) "CCNP PAPER PASS (>=825)" else "BELOW 825 CISCO PASS", color = if (pass) TermEmerald else PacketRed, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 17.sp)
                    Text("Cisco Scaled Score: $scaled / 1000  ($correctCnt / $answeredCnt)", color = CiscoSky, fontFamily = FontFamily.Monospace, fontSize = 14.sp, fontWeight = FontWeight.Bold)
                    Spacer(Modifier.height(10.dp))
                    Button(onClick = { load(CcnpExamMode.PUNISHER, selectedTrack, selectedPaper) }) { Text("Drill Missed Items in Punisher") }
                }
            }
            return
        }

        val q = questions[idx.coerceIn(0, questions.lastIndex)]
        val isMulti = q.correctIndices.size > 1 || q.itemType == "MULTI_SELECT"

        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
            Text("Q ${idx + 1}/${questions.size} • ${q.paperCode} • ${q.itemType} • ${q.provenance}", color = CiscoSky, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
            Text(
                if (mode == CcnpExamMode.PAPER_MOCK) "${secondsLeft / 60}m ${secondsLeft % 60}s" else "Est: ${container.cliEngine.computeCiscoScaledScore(correctCnt, answeredCnt.coerceAtLeast(1))}",
                color = TermEmerald,
                fontFamily = FontFamily.Monospace,
                fontWeight = FontWeight.Bold,
                fontSize = 11.sp,
            )
        }
        Spacer(Modifier.height(6.dp))

        LazyColumn(modifier = Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            item {
                Card(colors = CardDefaults.cardColors(containerColor = TermCard), modifier = Modifier.fillMaxWidth()) {
                    Text(q.stem, color = TermText, fontSize = 14.sp, lineHeight = 20.sp, modifier = Modifier.padding(12.dp))
                }
            }
            items(q.options.size) { oi ->
                val isSel = oi in selected
                val isCor = oi in q.correctIndices
                val border = when {
                    revealed && isCor -> TermEmerald
                    revealed && isSel && !isCor -> PacketRed
                    isSel -> CiscoSky
                    else -> TermCard
                }
                Row(
                    Modifier.fillMaxWidth()
                        .background(if (isSel) TermCard else TermSurface, RoundedCornerShape(10.dp))
                        .border(1.5.dp, border, RoundedCornerShape(10.dp))
                        .clickable(enabled = !revealed) { selected = if (isMulti) { if (isSel) selected - oi else selected + oi } else setOf(oi) }
                        .padding(12.dp),
                ) {
                    Text("${'A' + oi}. ", color = border, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold)
                    Text(q.options[oi], color = TermText, fontSize = 13.sp)
                }
            }

            if (revealed) {
                val ok = selected == q.correctIndices.toSet()
                item {
                    Card(colors = CardDefaults.cardColors(containerColor = TermCard), modifier = Modifier.fillMaxWidth().border(1.dp, if (ok) TermEmerald else PacketOrange, RoundedCornerShape(12.dp))) {
                        Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            Text(if (ok) "VERIFIED CISCO SPEC ANSWER" else "FORENSIC RFC / CLI AUDIT", color = if (ok) TermEmerald else PacketRed, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                            if (q.communityKeyCorrected || q.communityTrapWarning.isNotBlank()) {
                                Column(Modifier.fillMaxWidth().background(PacketOrange.copy(alpha = 0.14f), RoundedCornerShape(8.dp)).border(1.dp, PacketOrange, RoundedCornerShape(8.dp)).padding(10.dp)) {
                                    Text("CLASSIC CISCO COMMUNITY-KEY TRAP", color = PacketOrange, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                                    Text(q.communityTrapWarning, color = TermText, fontSize = 12.sp)
                                }
                            }
                            Text(q.explanationRight, color = TermText, fontSize = 13.sp)
                            q.options.indices.forEach { oi ->
                                val tag = if (oi in q.correctIndices) "[RIGHT]" else "[WRONG]"
                                Text("$tag ${'A' + oi}: ${q.distractorAnalysis[oi] ?: ""}", color = if (oi in q.correctIndices) TermEmerald else TermMuted, fontSize = 12.sp)
                            }
                            Text("Official Reference: ${q.officialCitation}", color = CiscoSky, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                                OutlinedButton(onClick = { container.repository.saveQuestionToCramVault(q); toast = "Saved to Cram Vault" }, modifier = Modifier.weight(1f)) { Text("Save to Cram", fontSize = 11.sp) }
                                OutlinedButton(onClick = { container.repository.generateFlashcardFromQuestion(q); toast = "Flashcard generated" }, modifier = Modifier.weight(1f)) { Text("+ Flashcard", fontSize = 11.sp) }
                            }
                            if (toast.isNotBlank()) Text(toast, color = TermEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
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
                colors = ButtonDefaults.buttonColors(containerColor = CiscoCobalt, contentColor = TermText),
                modifier = Modifier.fillMaxWidth(),
            ) { Text("Verify & Forensic Audit", fontWeight = FontWeight.Bold) }
        } else {
            Button(
                onClick = { toast = ""; if (idx + 1 >= questions.size) finished = true else { idx++; selected = emptySet(); revealed = false } },
                colors = ButtonDefaults.buttonColors(containerColor = TermEmerald, contentColor = TermBg),
                modifier = Modifier.fillMaxWidth(),
            ) { Text(if (idx + 1 >= questions.size) "Finish & Compute Cisco Score" else "Next Question ->", fontWeight = FontWeight.Bold) }
        }
    }
}
