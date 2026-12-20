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
import com.certforge.hcip5gcore.model.LessonItem
import com.certforge.hcip5gcore.ui.components.SignalingLadderCard
import com.certforge.hcip5gcore.ui.theme.*

@Composable
fun CourseworkAcademyScreen(container: Core5GContainer) {
    val domains = remember { container.repository.getDomains() }
    var selectedDomain by remember { mutableStateOf("ALL") }
    var refreshKey by remember { mutableIntStateOf(0) }
    val lessons = remember(selectedDomain, refreshKey) { container.repository.getLessons(selectedDomain) }
    var activeLesson by remember { mutableStateOf<LessonItem?>(null) }

    if (activeLesson != null) {
        val ls = activeLesson!!
        var showCheckpointAnswer by remember(ls.id) { mutableStateOf(false) }
        var isDone by remember(ls.id) { mutableStateOf(ls.completed) }

        LazyColumn(
            modifier = Modifier.fillMaxSize().background(NocSlateBg).padding(horizontal = 14.dp),
            contentPadding = PaddingValues(vertical = 12.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            item {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween, verticalAlignment = Alignment.CenterVertically) {
                    OutlinedButton(onClick = { activeLesson = null }) { Text("<- Chapters") }
                    FilterChip(
                        selected = isDone,
                        onClick = {
                            isDone = !isDone
                            container.repository.toggleLessonComplete(ls.id, isDone)
                            refreshKey++
                        },
                        label = { Text(if (isDone) "Chapter Mastered" else "Mark Complete") },
                    )
                }
            }
            item {
                Text("CH ${ls.chapterNum} • ${ls.domainId} • ${ls.readingMin} min read", color = SignalCyan, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                Text(ls.title, color = NocTextPrimary, fontSize = 20.sp, fontWeight = FontWeight.Bold)
            }
            if (ls.diagramType.isNotBlank() && ls.diagramType != "NONE") {
                item { SignalingLadderCard(ls.diagramType) }
            }
            item {
                Card(colors = CardDefaults.cardColors(containerColor = NocSurface), shape = RoundedCornerShape(10.dp)) {
                    Text(ls.contentMd, color = NocTextPrimary, fontSize = 14.sp, lineHeight = 21.sp, modifier = Modifier.padding(14.dp))
                }
            }
            if (ls.codeExample.isNotBlank()) {
                item {
                    Column(
                        modifier = Modifier
                            .fillMaxWidth()
                            .background(NocCard, RoundedCornerShape(10.dp))
                            .border(1.dp, SignalCyan.copy(alpha = 0.4f), RoundedCornerShape(10.dp))
                            .padding(12.dp),
                    ) {
                        Text("HUAWEI 5GC MML / CONFIG EXAMPLE", color = SignalCyan, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold)
                        Spacer(Modifier.height(6.dp))
                        Text(ls.codeExample, color = SignalEmerald, fontFamily = FontFamily.Monospace, fontSize = 12.sp)
                    }
                }
            }
            if (ls.examCallout.isNotBlank()) {
                item {
                    Card(
                        colors = CardDefaults.cardColors(containerColor = SignalAmber.copy(alpha = 0.14f)),
                        modifier = Modifier.fillMaxWidth().border(1.dp, SignalAmber.copy(alpha = 0.6f), RoundedCornerShape(10.dp)),
                    ) {
                        Column(Modifier.padding(12.dp)) {
                            Text("WHY H35-651 TESTS THIS", color = SignalAmber, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                            Spacer(Modifier.height(4.dp))
                            Text(ls.examCallout, color = NocTextPrimary, fontSize = 13.sp)
                        }
                    }
                }
            }
            if (ls.checkpointQ.isNotBlank()) {
                item {
                    Card(colors = CardDefaults.cardColors(containerColor = NocCard), modifier = Modifier.fillMaxWidth()) {
                        Column(Modifier.padding(12.dp)) {
                            Text("CHAPTER MASTERY CHECKPOINT", color = SignalCyan, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                            Spacer(Modifier.height(6.dp))
                            Text(ls.checkpointQ, color = NocTextPrimary, fontSize = 13.sp, fontWeight = FontWeight.SemiBold)
                            Spacer(Modifier.height(8.dp))
                            Button(onClick = { showCheckpointAnswer = !showCheckpointAnswer }) {
                                Text(if (showCheckpointAnswer) "Hide Verified Answer" else "Reveal Verified Answer")
                            }
                            if (showCheckpointAnswer) {
                                Spacer(Modifier.height(8.dp))
                                Text(ls.checkpointA, color = SignalEmerald, fontSize = 13.sp)
                            }
                        }
                    }
                }
            }
        }
        return
    }

    Column(Modifier.fillMaxSize().background(NocSlateBg).padding(horizontal = 14.dp, vertical = 10.dp)) {
        Text("COURSEWORK ACADEMY // 3GPP + HUAWEI 5GC", color = SignalCyan, fontFamily = FontFamily.Monospace, fontSize = 12.sp, fontWeight = FontWeight.Bold)
        Spacer(Modifier.height(8.dp))
        Row(
            modifier = Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()),
            horizontalArrangement = Arrangement.spacedBy(6.dp),
        ) {
            FilterChip(selected = selectedDomain == "ALL", onClick = { selectedDomain = "ALL" }, label = { Text("All (${lessons.size})") })
            domains.forEach { d ->
                FilterChip(
                    selected = selectedDomain == d.id,
                    onClick = { selectedDomain = d.id },
                    label = { Text("${d.code} (${d.weightPct}%)") },
                )
            }
        }
        Spacer(Modifier.height(8.dp))
        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            items(lessons) { ls ->
                Card(
                    colors = CardDefaults.cardColors(containerColor = NocSurface),
                    modifier = Modifier.fillMaxWidth().clickable { activeLesson = ls },
                    shape = RoundedCornerShape(10.dp),
                ) {
                    Column(Modifier.padding(12.dp)) {
                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                            Text("CH ${ls.chapterNum} • ${ls.domainId} • ${ls.diagramType}", color = SignalCyan, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                            if (ls.completed) {
                                Text("DONE", color = SignalEmerald, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                            }
                        }
                        Spacer(Modifier.height(4.dp))
                        Text(ls.title, color = NocTextPrimary, fontWeight = FontWeight.SemiBold, fontSize = 15.sp)
                        Spacer(Modifier.height(4.dp))
                        Text(ls.examCallout.ifBlank { ls.contentMd.take(120) }, color = NocTextMuted, fontSize = 12.sp, maxLines = 2)
                    }
                }
            }
        }
    }
}
