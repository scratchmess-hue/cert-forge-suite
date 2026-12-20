package com.certforge.hcip5gcore.ui.screens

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
import com.certforge.hcip5gcore.di.Core5GContainer
import com.certforge.hcip5gcore.model.QuestionItem
import com.certforge.hcip5gcore.ui.theme.*
import kotlinx.coroutines.delay

enum class Core5GExamMode { STUDY, MOCK_90M, PUNISHER }

@Composable
fun ExamAndPunisherScreen(
    container: Core5GContainer,
    initialMode: Core5GExamMode = Core5GExamMode.STUDY,
) {
    var mode by remember { mutableStateOf(initialMode) }
    var questions by remember { mutableStateOf<List<QuestionItem>>(emptyList()) }
    var currentIndex by remember { mutableIntStateOf(0) }
    var selectedIndices by remember { mutableStateOf<Set<Int>>(emptySet()) }
    var revealed by remember { mutableStateOf(false) }
    var correctCount by remember { mutableIntStateOf(0) }
    var answeredCount by remember { mutableIntStateOf(0) }
    var secondsLeft by remember { mutableIntStateOf(90 * 60) }
    var finished by remember { mutableStateOf(false) }
    var toastMsg by remember { mutableStateOf("") }

    fun loadMode(newMode: Core5GExamMode) {
        mode = newMode
        questions = when (newMode) {
            Core5GExamMode.MOCK_90M -> container.repository.getQuestions(limit = 200).shuffled().take(60)
            Core5GExamMode.PUNISHER -> container.repository.getPunisherQuestions(limit = 40)
            Core5GExamMode.STUDY -> container.repository.getQuestions(limit = 200)
        }
        currentIndex = 0
        selectedIndices = emptySet()
        revealed = false
        correctCount = 0
        answeredCount = 0
        secondsLeft = 90 * 60
        finished = false
        toastMsg = ""
    }

    LaunchedEffect(initialMode) { loadMode(initialMode) }
    LaunchedEffect(mode, finished) {
        while (mode == Core5GExamMode.MOCK_90M && !finished && secondsLeft > 0) {
            delay(1000L)
            secondsLeft--
        }
    }

    Column(Modifier.fillMaxSize().background(NocSlateBg).padding(horizontal = 14.dp, vertical = 10.dp)) {
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            FilterChip(selected = mode == Core5GExamMode.STUDY, onClick = { loadMode(Core5GExamMode.STUDY) }, label = { Text("Study", fontSize = 11.sp) })
            FilterChip(selected = mode == Core5GExamMode.MOCK_90M, onClick = { loadMode(Core5GExamMode.MOCK_90M) }, label = { Text("90m Mock", fontSize = 11.sp) })
            FilterChip(selected = mode == Core5GExamMode.PUNISHER, onClick = { loadMode(Core5GExamMode.PUNISHER) }, label = { Text("Punisher 95%", fontSize = 11.sp) })
        }

        Spacer(Modifier.height(8.dp))

        if (questions.isEmpty()) {
            Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                Text("All Punisher items mastered (>=95%)! Switch to Mock or Study Mode.", color = SignalEmerald, fontWeight = FontWeight.Bold)
            }
            return
        }

        if (finished) {
            val scaledScore = if (answeredCount == 0) 0 else ((correctCount * 1000.0) / answeredCount).toInt()
            val passed = scaledScore >= 600
            Card(colors = CardDefaults.cardColors(containerColor = NocCard), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(16.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                    Text(if (passed) "EXAM PASS — H35-651 READY" else "BELOW PASS THRESHOLD (600/1000)", color = if (passed) SignalEmerald else SignalRed, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 16.sp)
                    Spacer(Modifier.height(8.dp))
                    Text("Scaled Score: $scaledScore / 1000  ($correctCount / $answeredCount correct)", color = NocTextPrimary, fontSize = 15.sp, fontWeight = FontWeight.SemiBold)
                    Spacer(Modifier.height(12.dp))
                    Button(onClick = { loadMode(Core5GExamMode.PUNISHER) }) { Text("Drill Missed Items in Punisher") }
                }
            }
            return
        }

        val q = questions[currentIndex.coerceIn(0, questions.lastIndex)]
        val isMulti = q.correctIndices.size > 1 || q.itemType == "MULTI_SELECT"

        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween, verticalAlignment = Alignment.CenterVertically) {
            Text(
                "Q ${currentIndex + 1}/${questions.size} • ${q.domainId} • ${q.itemType} • ${q.provenance}",
                color = SignalCyan,
                fontFamily = FontFamily.Monospace,
                fontSize = 10.sp,
            )
            if (mode == Core5GExamMode.MOCK_90M) {
                Text(
                    "${secondsLeft / 60}:${(secondsLeft % 60).toString().padStart(2, '0')}",
                    color = SignalAmber,
                    fontFamily = FontFamily.Monospace,
                    fontWeight = FontWeight.Bold,
                    fontSize = 12.sp,
                )
            } else {
                Text("Acc: $correctCount/$answeredCount", color = SignalEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
            }
        }

        Spacer(Modifier.height(8.dp))

        LazyColumn(modifier = Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            item {
                Card(colors = CardDefaults.cardColors(containerColor = NocCard), modifier = Modifier.fillMaxWidth()) {
                    Column(Modifier.padding(12.dp)) {
                        if (isMulti) {
                            Text("SELECT ALL THAT APPLY (${q.correctIndices.size} correct)", color = SignalAmber, fontFamily = FontFamily.Monospace, fontSize = 10.sp, fontWeight = FontWeight.Bold)
                            Spacer(Modifier.height(4.dp))
                        }
                        Text(q.stem, color = NocTextPrimary, fontSize = 14.sp, lineHeight = 20.sp, fontWeight = FontWeight.Medium)
                    }
                }
            }

            items(q.options.size) { idx ->
                val optText = q.options[idx]
                val isSelected = idx in selectedIndices
                val isCorrectOpt = idx in q.correctIndices
                val borderColor = when {
                    revealed && isCorrectOpt -> SignalEmerald
                    revealed && isSelected && !isCorrectOpt -> SignalRed
                    isSelected -> SignalCyan
                    else -> NocCard
                }
                val bgColor = when {
                    revealed && isCorrectOpt -> SignalEmerald.copy(alpha = 0.14f)
                    revealed && isSelected && !isCorrectOpt -> SignalRed.copy(alpha = 0.14f)
                    isSelected -> SignalCyan.copy(alpha = 0.12f)
                    else -> NocSurface
                }
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .background(bgColor, RoundedCornerShape(10.dp))
                        .border(1.5.dp, borderColor, RoundedCornerShape(10.dp))
                        .clickable(enabled = !revealed) {
                            selectedIndices = if (isMulti) {
                                if (isSelected) selectedIndices - idx else selectedIndices + idx
                            } else {
                                setOf(idx)
                            }
                        }
                        .padding(12.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Text(('A' + idx).toString() + ".", color = borderColor, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 13.sp)
                    Spacer(Modifier.width(10.dp))
                    Text(optText, color = NocTextPrimary, fontSize = 13.sp, modifier = Modifier.weight(1f))
                }
            }

            if (revealed) {
                item {
                    val userCorrect = selectedIndices == q.correctIndices.toSet()
                    Card(
                        colors = CardDefaults.cardColors(containerColor = NocCard),
                        modifier = Modifier.fillMaxWidth().border(1.dp, if (userCorrect) SignalEmerald else SignalAmber, RoundedCornerShape(12.dp)),
                    ) {
                        Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            Text(
                                if (userCorrect) "VERIFIED CORRECT — FORENSIC BREAKDOWN" else "INCORRECT — FORENSIC ANSWER AUDIT",
                                color = if (userCorrect) SignalEmerald else SignalRed,
                                fontFamily = FontFamily.Monospace,
                                fontWeight = FontWeight.Bold,
                                fontSize = 12.sp,
                            )

                            if (q.communityKeyCorrected || q.communityTrapWarning.isNotBlank()) {
                                Column(
                                    modifier = Modifier
                                        .fillMaxWidth()
                                        .background(SignalAmber.copy(alpha = 0.16f), RoundedCornerShape(8.dp))
                                        .border(1.dp, SignalAmber, RoundedCornerShape(8.dp))
                                        .padding(10.dp),
                                ) {
                                    Text("COMMUNITY-TRAP WARNING (PUBLIC KEY AUDITED)", color = SignalAmber, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                                    Text(q.communityTrapWarning, color = NocTextPrimary, fontSize = 12.sp)
                                }
                            }

                            Text("Verified Technical Proof:", color = SignalCyan, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                            Text(q.explanationRight, color = NocTextPrimary, fontSize = 13.sp, lineHeight = 19.sp)

                            Text("Step-by-Step Distractor Elimination:", color = SignalCyan, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                            q.options.indices.forEach { oi ->
                                val tag = if (oi in q.correctIndices) "[RIGHT]" else "[WRONG]"
                                val clr = if (oi in q.correctIndices) SignalEmerald else NocTextMuted
                                val rationale = q.distractorAnalysis[oi] ?: ""
                                Text("$tag ${'A' + oi}: $rationale", color = clr, fontSize = 12.sp)
                            }

                            Text("Official Standard: ${q.officialCitation}", color = SignalAmber, fontFamily = FontFamily.Monospace, fontSize = 11.sp)

                            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                                OutlinedButton(
                                    onClick = {
                                        container.repository.saveQuestionToCramVault(q)
                                        toastMsg = "Saved to Cram Vault!"
                                    },
                                    modifier = Modifier.weight(1f),
                                ) { Text("Save to Cram Vault", fontSize = 11.sp) }
                                OutlinedButton(
                                    onClick = {
                                        container.repository.generateFlashcardFromQuestion(q)
                                        toastMsg = "Flashcard generated!"
                                    },
                                    modifier = Modifier.weight(1f),
                                ) { Text("+ Flashcard", fontSize = 11.sp) }
                            }
                            if (toastMsg.isNotBlank()) {
                                Text(toastMsg, color = SignalEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                            }
                        }
                    }
                }
            }
        }

        Spacer(Modifier.height(8.dp))
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            if (!revealed) {
                Button(
                    onClick = {
                        if (selectedIndices.isNotEmpty()) {
                            val ok = selectedIndices == q.correctIndices.toSet()
                            answeredCount++
                            if (ok) correctCount++
                            container.repository.recordQuestionAttempt(q.id, ok)
                            revealed = true
                        }
                    },
                    enabled = selectedIndices.isNotEmpty(),
                    colors = ButtonDefaults.buttonColors(containerColor = SignalCyan, contentColor = NocSlateBg),
                    modifier = Modifier.weight(1f),
                ) { Text("Submit & Forensic Audit", fontWeight = FontWeight.Bold) }
            } else {
                Button(
                    onClick = {
                        toastMsg = ""
                        if (currentIndex + 1 >= questions.size) {
                            finished = true
                        } else {
                            currentIndex++
                            selectedIndices = emptySet()
                            revealed = false
                        }
                    },
                    colors = ButtonDefaults.buttonColors(containerColor = SignalEmerald, contentColor = NocSlateBg),
                    modifier = Modifier.weight(1f),
                ) { Text(if (currentIndex + 1 >= questions.size) "Finish & Score" else "Next Question ->", fontWeight = FontWeight.Bold) }
            }
        }
    }
}
