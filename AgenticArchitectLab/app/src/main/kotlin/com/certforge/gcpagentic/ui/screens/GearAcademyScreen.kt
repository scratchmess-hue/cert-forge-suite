package com.certforge.gcpagentic.ui.screens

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
import com.certforge.gcpagentic.di.AgenticContainer
import com.certforge.gcpagentic.model.LessonItem
import com.certforge.gcpagentic.ui.components.CloudArchitectureCard
import com.certforge.gcpagentic.ui.theme.*

@Composable
fun GearAcademyScreen(container: AgenticContainer) {
    val cs = MaterialTheme.colorScheme
    val domains = remember { container.repository.getDomains() }
    var selectedDom by remember { mutableStateOf("ALL") }
    var refreshKey by remember { mutableIntStateOf(0) }
    val lessons = remember(selectedDom, refreshKey) { container.repository.getLessons(selectedDom) }
    var activeLesson by remember { mutableStateOf<LessonItem?>(null) }

    if (activeLesson != null) {
        val ls = activeLesson!!
        var showAns by remember(ls.id) { mutableStateOf(false) }
        var done by remember(ls.id) { mutableStateOf(ls.completed) }

        LazyColumn(
            modifier = Modifier.fillMaxSize().background(cs.background).padding(horizontal = 14.dp),
            contentPadding = PaddingValues(vertical = 12.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            item {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween, verticalAlignment = Alignment.CenterVertically) {
                    OutlinedButton(onClick = { activeLesson = null }) { Text("<- GEAR Docs") }
                    FilterChip(
                        selected = done,
                        onClick = { done = !done; container.repository.toggleLessonComplete(ls.id, done); refreshKey++ },
                        label = { Text(if (done) "Completed" else "Mark Complete") },
                    )
                }
            }
            item {
                Text("CH ${ls.chapterNum} • ${ls.domainId} • ${ls.readingMin}m", color = cs.secondary, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                Text(ls.title, color = cs.onBackground, fontSize = 20.sp, fontWeight = FontWeight.Bold)
            }
            if (ls.diagramType.isNotBlank() && ls.diagramType != "NONE") {
                item { CloudArchitectureCard(ls.diagramType) }
            }
            item {
                Card(colors = CardDefaults.cardColors(containerColor = cs.surface), shape = RoundedCornerShape(10.dp)) {
                    Text(ls.contentMd, color = cs.onSurface, fontSize = 14.sp, lineHeight = 21.sp, modifier = Modifier.padding(14.dp))
                }
            }
            if (ls.codeExample.isNotBlank()) {
                item {
                    Column(
                        Modifier.fillMaxWidth()
                            .background(androidx.compose.ui.graphics.Color(0xFF071326), RoundedCornerShape(10.dp))
                            .border(1.dp, CloudTeal.copy(alpha = 0.5f), RoundedCornerShape(10.dp))
                            .padding(12.dp),
                    ) {
                        Text("GOOGLE CLOUD ADK / MCP / A2A CODE SPEC", color = CloudTeal, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold)
                        Spacer(Modifier.height(6.dp))
                        Text(ls.codeExample, color = androidx.compose.ui.graphics.Color(0xFFD7F9F1), fontFamily = FontFamily.Monospace, fontSize = 12.sp)
                    }
                }
            }
            if (ls.examCallout.isNotBlank()) {
                item {
                    Card(colors = CardDefaults.cardColors(containerColor = CloudAmber.copy(alpha = 0.14f)), modifier = Modifier.fillMaxWidth().border(1.dp, CloudAmber, RoundedCornerShape(10.dp))) {
                        Column(Modifier.padding(12.dp)) {
                            Text("WHY GCP PAA TESTS THIS", color = CloudAmber, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                            Text(ls.examCallout, color = cs.onBackground, fontSize = 13.sp)
                        }
                    }
                }
            }
            if (ls.checkpointQ.isNotBlank()) {
                item {
                    Card(colors = CardDefaults.cardColors(containerColor = cs.surfaceVariant), modifier = Modifier.fillMaxWidth()) {
                        Column(Modifier.padding(12.dp)) {
                            Text("ARCHITECTURE CHECKPOINT", color = cs.primary, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                            Spacer(Modifier.height(4.dp))
                            Text(ls.checkpointQ, color = cs.onSurface, fontSize = 13.sp, fontWeight = FontWeight.SemiBold)
                            Spacer(Modifier.height(8.dp))
                            Button(onClick = { showAns = !showAns }) { Text(if (showAns) "Hide Answer" else "Reveal Verified Answer") }
                            if (showAns) {
                                Spacer(Modifier.height(8.dp))
                                Text(ls.checkpointA, color = CloudGreen, fontSize = 13.sp)
                            }
                        }
                    }
                }
            }
        }
        return
    }

    Column(Modifier.fillMaxSize().background(cs.background).padding(horizontal = 14.dp, vertical = 10.dp)) {
        Text("GOOGLE CLOUD AGENTIC ENGINEERING ACADEMY", color = cs.secondary, fontFamily = FontFamily.Monospace, fontSize = 12.sp, fontWeight = FontWeight.Bold)
        Spacer(Modifier.height(8.dp))
        Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            FilterChip(selected = selectedDom == "ALL", onClick = { selectedDom = "ALL" }, label = { Text("All (${lessons.size})") })
            domains.forEach { d -> FilterChip(selected = selectedDom == d.id, onClick = { selectedDom = d.id }, label = { Text("${d.code} (~${d.weightPct}%)") }) }
        }
        Spacer(Modifier.height(8.dp))
        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            items(lessons) { ls ->
                Card(colors = CardDefaults.cardColors(containerColor = cs.surface), modifier = Modifier.fillMaxWidth().clickable { activeLesson = ls }, shape = RoundedCornerShape(10.dp)) {
                    Column(Modifier.padding(12.dp)) {
                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                            Text("CH ${ls.chapterNum} • ${ls.domainId} • ${ls.diagramType}", color = cs.primary, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                            if (ls.completed) Text("DONE", color = CloudGreen, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                        }
                        Spacer(Modifier.height(4.dp))
                        Text(ls.title, color = cs.onSurface, fontWeight = FontWeight.SemiBold, fontSize = 15.sp)
                        Text(ls.examCallout.ifBlank { ls.contentMd.take(120) }, color = cs.onSurfaceVariant, fontSize = 12.sp, maxLines = 2)
                    }
                }
            }
        }
    }
}
