package com.certforge.ccnpnexus.ui.screens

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
import com.certforge.ccnpnexus.di.CcnpContainer
import com.certforge.ccnpnexus.model.LessonItem
import com.certforge.ccnpnexus.ui.components.CcnpTopologyCard
import com.certforge.ccnpnexus.ui.theme.*

@Composable
fun CcnpAcademyScreen(container: CcnpContainer) {
    val domains = remember { container.repository.getDomains() }
    var selectedTrack by remember { mutableStateOf("ALL") }
    var refreshKey by remember { mutableIntStateOf(0) }
    val lessons = remember(selectedTrack, refreshKey) { container.repository.getLessons(selectedTrack) }
    var activeLesson by remember { mutableStateOf<LessonItem?>(null) }

    if (activeLesson != null) {
        val ls = activeLesson!!
        var showAns by remember(ls.id) { mutableStateOf(false) }
        var done by remember(ls.id) { mutableStateOf(ls.completed) }

        LazyColumn(
            modifier = Modifier.fillMaxSize().background(TermBg).padding(horizontal = 14.dp),
            contentPadding = PaddingValues(vertical = 12.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            item {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween, verticalAlignment = Alignment.CenterVertically) {
                    OutlinedButton(onClick = { activeLesson = null }) { Text("<- Chapters") }
                    FilterChip(
                        selected = done,
                        onClick = { done = !done; container.repository.toggleLessonComplete(ls.id, done); refreshKey++ },
                        label = { Text(if (done) "Mastered" else "Mark Complete") },
                    )
                }
            }
            item {
                Text("CH ${ls.chapterNum} • ${ls.domainId} • ${ls.readingMin}m", color = TermEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                Text(ls.title, color = TermText, fontSize = 19.sp, fontWeight = FontWeight.Bold)
            }
            if (ls.diagramType.isNotBlank() && ls.diagramType != "NONE") {
                item { CcnpTopologyCard(ls.diagramType) }
            }
            item {
                Card(colors = CardDefaults.cardColors(containerColor = TermSurface), shape = RoundedCornerShape(10.dp)) {
                    Text(ls.contentMd, color = TermText, fontSize = 14.sp, lineHeight = 21.sp, modifier = Modifier.padding(14.dp))
                }
            }
            if (ls.codeExample.isNotBlank()) {
                item {
                    Column(Modifier.fillMaxWidth().background(TermCard, RoundedCornerShape(10.dp)).border(1.dp, CiscoCobalt, RoundedCornerShape(10.dp)).padding(12.dp)) {
                        Text("IOS-XE / NX-OS / IOS-XR / IaC REFERENCE CONFIG", color = CiscoSky, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold)
                        Spacer(Modifier.height(6.dp))
                        Text(ls.codeExample, color = TermEmerald, fontFamily = FontFamily.Monospace, fontSize = 12.sp)
                    }
                }
            }
            if (ls.examCallout.isNotBlank()) {
                item {
                    Card(colors = CardDefaults.cardColors(containerColor = PacketOrange.copy(alpha = 0.14f)), modifier = Modifier.fillMaxWidth().border(1.dp, PacketOrange, RoundedCornerShape(10.dp))) {
                        Column(Modifier.padding(12.dp)) {
                            Text("CISCO CCNP EXAM CALLOUT", color = PacketOrange, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                            Text(ls.examCallout, color = TermText, fontSize = 13.sp)
                        }
                    }
                }
            }
            if (ls.checkpointQ.isNotBlank()) {
                item {
                    Card(colors = CardDefaults.cardColors(containerColor = TermCard), modifier = Modifier.fillMaxWidth()) {
                        Column(Modifier.padding(12.dp)) {
                            Text("CHAPTER CHECKPOINT", color = CiscoSky, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                            Spacer(Modifier.height(4.dp))
                            Text(ls.checkpointQ, color = TermText, fontSize = 13.sp, fontWeight = FontWeight.SemiBold)
                            Spacer(Modifier.height(8.dp))
                            Button(onClick = { showAns = !showAns }) { Text(if (showAns) "Hide Answer" else "Reveal Verified Answer") }
                            if (showAns) {
                                Spacer(Modifier.height(8.dp))
                                Text(ls.checkpointA, color = TermEmerald, fontSize = 13.sp)
                            }
                        }
                    }
                }
            }
        }
        return
    }

    Column(Modifier.fillMaxSize().background(TermBg).padding(horizontal = 14.dp, vertical = 10.dp)) {
        Text("CCNP 2026 MODULAR ACADEMY (ALL 8 ACTIVE TRACKS)", color = TermEmerald, fontFamily = FontFamily.Monospace, fontSize = 12.sp, fontWeight = FontWeight.Bold)
        Spacer(Modifier.height(8.dp))
        Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            FilterChip(selected = selectedTrack == "ALL", onClick = { selectedTrack = "ALL" }, label = { Text("All (${lessons.size})") })
            domains.forEach { d -> FilterChip(selected = selectedTrack == d.id, onClick = { selectedTrack = d.id }, label = { Text(d.code, fontSize = 10.sp) }) }
        }
        Spacer(Modifier.height(8.dp))
        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            items(lessons) { ls ->
                Card(colors = CardDefaults.cardColors(containerColor = TermSurface), modifier = Modifier.fillMaxWidth().clickable { activeLesson = ls }, shape = RoundedCornerShape(10.dp)) {
                    Column(Modifier.padding(12.dp)) {
                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                            Text("CH ${ls.chapterNum} • ${ls.domainId} • ${ls.diagramType}", color = CiscoSky, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                            if (ls.completed) Text("DONE", color = TermEmerald, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                        }
                        Spacer(Modifier.height(4.dp))
                        Text(ls.title, color = TermText, fontWeight = FontWeight.SemiBold, fontSize = 15.sp)
                        Text(ls.examCallout.ifBlank { ls.contentMd.take(120) }, color = TermMuted, fontSize = 12.sp, maxLines = 2)
                    }
                }
            }
        }
    }
}
