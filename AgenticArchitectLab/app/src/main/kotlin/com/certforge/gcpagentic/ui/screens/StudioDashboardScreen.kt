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
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.certforge.gcpagentic.di.AgenticContainer
import com.certforge.gcpagentic.model.SearchResultItem
import com.certforge.gcpagentic.ui.theme.*

@Composable
fun StudioDashboardScreen(
    container: AgenticContainer,
    darkStudio: Boolean,
    onToggleTheme: () -> Unit,
    onNavigateTab: (Int) -> Unit,
    onLaunchGate1Mock: () -> Unit,
    onLaunchPunisher: () -> Unit,
) {
    val cs = MaterialTheme.colorScheme
    val meta = remember { container.repository.getMeta() }
    val mastery = remember { container.repository.getDomainMastery() }
    val dueCards = remember { container.repository.getDueFlashcardCount() }
    var q by remember { mutableStateOf("") }
    var hits by remember { mutableStateOf<List<SearchResultItem>>(emptyList()) }

    LazyColumn(
        modifier = Modifier.fillMaxSize().background(cs.background).padding(horizontal = 14.dp),
        contentPadding = PaddingValues(vertical = 12.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        item {
            Card(
                colors = CardDefaults.cardColors(containerColor = cs.surface),
                modifier = Modifier.fillMaxWidth().border(1.5.dp, cs.secondary.copy(alpha = 0.6f), RoundedCornerShape(14.dp)),
                shape = RoundedCornerShape(14.dp),
            ) {
                Column(Modifier.padding(14.dp)) {
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween, verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Text("AGENTIC ARCHITECT LAB // CLOUD STUDIO", color = cs.secondary, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold)
                            Text("Google Cloud Professional Agentic Architect", color = cs.onSurface, fontSize = 18.sp, fontWeight = FontWeight.Bold)
                        }
                        FilledTonalButton(
                            onClick = onToggleTheme,
                            contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                        ) { Text(if (darkStudio) "Light" else "Dark", fontSize = 11.sp) }
                    }
                    Spacer(Modifier.height(6.dp))
                    Text("GA Nov 2026 Dual-Gate Parity: Gate 1 MCQ (55Q / 120m) + Gate 2 Offline Hands-On Skills Lab", color = cs.onSurfaceVariant, fontSize = 12.sp)
                    Spacer(Modifier.height(10.dp))
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        StudioStat("GATE 1 Qs", meta["total_questions"] ?: "130", cs.primary, Modifier.weight(1f))
                        StudioStat("GATE 2 LABS", meta["total_labs"] ?: "25", cs.secondary, Modifier.weight(1f))
                        StudioStat("FSRS DUE", dueCards.toString(), CloudGreen, Modifier.weight(1f))
                        StudioStat("CRAM", meta["total_cram_items"] ?: "60", CloudAmber, Modifier.weight(1f))
                    }
                    Spacer(Modifier.height(12.dp))
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Button(onClick = onLaunchGate1Mock, modifier = Modifier.weight(1f)) {
                            Text("Gate 1 Mock (120m)", fontSize = 11.sp, fontWeight = FontWeight.Bold)
                        }
                        Button(
                            onClick = { onNavigateTab(2) },
                            colors = ButtonDefaults.buttonColors(containerColor = CloudTeal, contentColor = androidx.compose.ui.graphics.Color(0xFF00201A)),
                            modifier = Modifier.weight(1f),
                        ) { Text("Gate 2 Code Lab", fontSize = 11.sp, fontWeight = FontWeight.Bold) }
                    }
                    Spacer(Modifier.height(6.dp))
                    OutlinedButton(onClick = onLaunchPunisher, modifier = Modifier.fillMaxWidth()) {
                        Text("Launch Weakest-Domain Punisher (Target 95%)", fontSize = 12.sp)
                    }
                }
            }
        }

        item {
            OutlinedTextField(
                value = q,
                onValueChange = { q = it; hits = container.repository.searchAll(it) },
                label = { Text("FTS5 Search (ADK, A2A, MCP, Model Armor, SPIFFE, SKILL.md...)", fontSize = 12.sp) },
                singleLine = true,
                modifier = Modifier.fillMaxWidth(),
            )
        }

        if (hits.isNotEmpty()) {
            items(hits.take(8)) { h ->
                Card(
                    colors = CardDefaults.cardColors(containerColor = cs.surface),
                    modifier = Modifier.fillMaxWidth().clickable {
                        when (h.entityType) { "lesson" -> onNavigateTab(1); "lab" -> onNavigateTab(2); "question" -> onNavigateTab(3); else -> onNavigateTab(4) }
                    },
                ) {
                    Column(Modifier.padding(10.dp)) {
                        Text("[${h.entityType.uppercase()}] ${h.title}", color = cs.primary, fontSize = 13.sp, fontWeight = FontWeight.SemiBold)
                        Text(h.snippet, color = cs.onSurfaceVariant, fontSize = 12.sp, maxLines = 2)
                    }
                }
            }
        }

        item { Text("2026 EXAM SECTIONS & WEIGHTS (13 / 17 / 33 / 22 / 15)", color = cs.secondary, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold) }

        items(mastery) { m ->
            Card(colors = CardDefaults.cardColors(containerColor = cs.surface), modifier = Modifier.fillMaxWidth().clickable { onNavigateTab(1) }, shape = RoundedCornerShape(10.dp)) {
                Column(Modifier.padding(12.dp)) {
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                        Text("${m.domain.code}: ${m.domain.name}", color = cs.onSurface, fontWeight = FontWeight.SemiBold, fontSize = 13.sp, modifier = Modifier.weight(1f))
                        Text("~${m.domain.weightPct}%", color = cs.secondary, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 13.sp)
                    }
                    Spacer(Modifier.height(4.dp))
                    Text(m.domain.summary, color = cs.onSurfaceVariant, fontSize = 11.sp, maxLines = 2)
                    Spacer(Modifier.height(6.dp))
                    LinearProgressIndicator(
                        progress = { (m.accuracyPct / 100f).coerceIn(0f, 1f) },
                        modifier = Modifier.fillMaxWidth().height(6.dp),
                        color = if (m.accuracyPct >= 85) CloudGreen else cs.primary,
                        trackColor = cs.surfaceVariant,
                    )
                    Spacer(Modifier.height(4.dp))
                    Text("Attempted ${m.attempted}/${m.totalQuestions} • Mastery ${m.accuracyPct}%", color = cs.onSurfaceVariant, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
                }
            }
        }
    }
}

@Composable
private fun StudioStat(label: String, value: String, accent: androidx.compose.ui.graphics.Color, modifier: Modifier) {
    val cs = MaterialTheme.colorScheme
    Column(
        modifier = modifier.background(cs.surfaceVariant, RoundedCornerShape(8.dp)).padding(vertical = 8.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Text(value, color = accent, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 16.sp)
        Text(label, color = cs.onSurfaceVariant, fontFamily = FontFamily.Monospace, fontSize = 9.sp)
    }
}
