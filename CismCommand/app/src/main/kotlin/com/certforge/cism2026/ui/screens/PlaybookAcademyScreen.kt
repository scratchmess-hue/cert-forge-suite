package com.certforge.cism2026.ui.screens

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
import com.certforge.cism2026.di.CismContainer
import com.certforge.cism2026.model.LessonItem
import com.certforge.cism2026.ui.components.ExecutiveArchitectureDiagram
import com.certforge.cism2026.ui.theme.*

@Composable
fun PlaybookAcademyScreen(container: CismContainer) {
    val domains = remember { container.repository.getDomains() }
    var selectedDomain by remember { mutableStateOf("ALL") }
    var refreshKey by remember { mutableIntStateOf(0) }
    val lessons = remember(selectedDomain, refreshKey) { container.repository.getLessons(selectedDomain) }
    var activeLesson by remember { mutableStateOf<LessonItem?>(null) }

    if (activeLesson != null) {
        val ls = activeLesson!!
        var showAns by remember(ls.id) { mutableStateOf(false) }
        var done by remember(ls.id) { mutableStateOf(ls.completed) }

        LazyColumn(
            modifier = Modifier.fillMaxSize().background(ExecCharcoal).padding(horizontal = 14.dp),
            contentPadding = PaddingValues(vertical = 12.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            item {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween, verticalAlignment = Alignment.CenterVertically) {
                    OutlinedButton(onClick = { activeLesson = null }) { Text("<- Playbook") }
                    FilterChip(
                        selected = done,
                        onClick = {
                            done = !done
                            container.repository.toggleLessonComplete(ls.id, done)
                            refreshKey++
                        },
                        label = { Text(if (done) "Briefed & Mastered" else "Mark Complete") },
                    )
                }
            }
            item {
                Text("CHAPTER ${ls.chapterNum} • ${ls.domainId} • ${ls.readingMin} min", color = ExecGold, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                Text(ls.title, color = ExecIvory, fontFamily = FontFamily.Serif, fontSize = 21.sp, fontWeight = FontWeight.Bold)
            }
            if (ls.diagramType.isNotBlank() && ls.diagramType != "NONE") {
                item { ExecutiveArchitectureDiagram(ls.diagramType) }
            }
            item {
                Card(colors = CardDefaults.cardColors(containerColor = ExecNavy), shape = RoundedCornerShape(10.dp)) {
                    Text(ls.contentMd, color = ExecIvory, fontSize = 14.sp, lineHeight = 22.sp, modifier = Modifier.padding(14.dp))
                }
            }
            if (ls.examCallout.isNotBlank()) {
                item {
                    Card(
                        colors = CardDefaults.cardColors(containerColor = ExecGold.copy(alpha = 0.14f)),
                        modifier = Modifier.fillMaxWidth().border(1.dp, ExecGold, RoundedCornerShape(10.dp)),
                    ) {
                        Column(Modifier.padding(12.dp)) {
                            Text("ISACA EXAMINER CALLOUT", color = ExecGold, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                            Spacer(Modifier.height(4.dp))
                            Text(ls.examCallout, color = ExecIvory, fontSize = 13.sp)
                        }
                    }
                }
            }
            if (ls.checkpointQ.isNotBlank()) {
                item {
                    Card(colors = CardDefaults.cardColors(containerColor = ExecCard), modifier = Modifier.fillMaxWidth()) {
                        Column(Modifier.padding(12.dp)) {
                            Text("EXECUTIVE CHECKPOINT", color = ExecSoftGold, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                            Spacer(Modifier.height(4.dp))
                            Text(ls.checkpointQ, color = ExecIvory, fontSize = 13.sp, fontWeight = FontWeight.SemiBold)
                            Spacer(Modifier.height(8.dp))
                            Button(
                                onClick = { showAns = !showAns },
                                colors = ButtonDefaults.buttonColors(containerColor = ExecGold, contentColor = ExecCharcoal),
                            ) { Text(if (showAns) "Hide Decision" else "Reveal ISACA Decision") }
                            if (showAns) {
                                Spacer(Modifier.height(8.dp))
                                Text(ls.checkpointA, color = ExecEmerald, fontSize = 13.sp)
                            }
                        }
                    }
                }
            }
        }
        return
    }

    Column(Modifier.fillMaxSize().background(ExecCharcoal).padding(horizontal = 14.dp, vertical = 10.dp)) {
        Text("CISM MANAGER'S PLAYBOOK (2026 ACTIVE OUTLINE)", color = ExecGold, fontFamily = FontFamily.Monospace, fontSize = 12.sp, fontWeight = FontWeight.Bold)
        Spacer(Modifier.height(8.dp))
        Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            FilterChip(selected = selectedDomain == "ALL", onClick = { selectedDomain = "ALL" }, label = { Text("All (${lessons.size})") })
            domains.forEach { d ->
                FilterChip(selected = selectedDomain == d.id, onClick = { selectedDomain = d.id }, label = { Text("${d.code} (${d.weightPct}%)") })
            }
        }
        Spacer(Modifier.height(8.dp))
        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            items(lessons) { ls ->
                Card(
                    colors = CardDefaults.cardColors(containerColor = ExecNavy),
                    modifier = Modifier.fillMaxWidth().clickable { activeLesson = ls },
                    shape = RoundedCornerShape(10.dp),
                ) {
                    Column(Modifier.padding(12.dp)) {
                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                            Text("CH ${ls.chapterNum} • ${ls.domainId} • ${ls.readingMin}m", color = ExecGold, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                            if (ls.completed) Text("MASTERED", color = ExecEmerald, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                        }
                        Spacer(Modifier.height(4.dp))
                        Text(ls.title, color = ExecIvory, fontFamily = FontFamily.Serif, fontWeight = FontWeight.Bold, fontSize = 15.sp)
                        Spacer(Modifier.height(4.dp))
                        Text(ls.examCallout.ifBlank { ls.contentMd.take(120) }, color = ExecMuted, fontSize = 12.sp, maxLines = 2)
                    }
                }
            }
        }
    }
}
