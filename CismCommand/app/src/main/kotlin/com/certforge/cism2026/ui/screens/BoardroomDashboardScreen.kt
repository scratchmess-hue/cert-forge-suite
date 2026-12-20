package com.certforge.cism2026.ui.screens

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
import com.certforge.cism2026.di.CismContainer
import com.certforge.cism2026.model.SearchResultItem
import com.certforge.cism2026.ui.theme.*

@Composable
fun BoardroomDashboardScreen(
    container: CismContainer,
    onNavigateTab: (Int) -> Unit,
    onLaunchMock: () -> Unit,
    onLaunchPunisher: () -> Unit,
) {
    val meta = remember { container.repository.getMeta() }
    val mastery = remember { container.repository.getDomainMastery() }
    val dueCards = remember { container.repository.getDueFlashcardCount() }
    var query by remember { mutableStateOf("") }
    var hits by remember { mutableStateOf<List<SearchResultItem>>(emptyList()) }

    LazyColumn(
        modifier = Modifier.fillMaxSize().background(ExecCharcoal).padding(horizontal = 14.dp),
        contentPadding = PaddingValues(vertical = 12.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        item {
            Card(
                colors = CardDefaults.cardColors(containerColor = ExecCard),
                modifier = Modifier.fillMaxWidth().border(1.5.dp, ExecGold.copy(alpha = 0.65f), RoundedCornerShape(14.dp)),
                shape = RoundedCornerShape(14.dp),
            ) {
                Column(Modifier.padding(16.dp)) {
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween, verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Text("CISM COMMAND // EXECUTIVE RISK BOARD", color = ExecGold, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold)
                            Text("ISACA CISM (2026 Active Outline)", color = ExecIvory, fontFamily = FontFamily.Serif, fontSize = 20.sp, fontWeight = FontWeight.Bold)
                        }
                        Surface(color = ExecGold.copy(alpha = 0.2f), shape = RoundedCornerShape(8.dp)) {
                            Text("2026 ECO", color = ExecGold, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold, modifier = Modifier.padding(horizontal = 8.dp, vertical = 4.dp))
                        }
                    }
                    Spacer(Modifier.height(6.dp))
                    Text("Parity: 150 Qs • 240 min • Scaled 200–800 (450 Pass) • Includes 2026 Enterprise & Security Architecture", color = ExecMuted, fontSize = 12.sp)
                    Spacer(Modifier.height(10.dp))
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        BoardMetric("QAE BANK", meta["total_questions"] ?: "140", ExecGold, Modifier.weight(1f))
                        BoardMetric("TABLETOPS", meta["total_labs"] ?: "20", ExecSoftGold, Modifier.weight(1f))
                        BoardMetric("FSRS DUE", dueCards.toString(), ExecEmerald, Modifier.weight(1f))
                        BoardMetric("CRAM", meta["total_cram_items"] ?: "60", ExecIvory, Modifier.weight(1f))
                    }
                    Spacer(Modifier.height(12.dp))
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Button(
                            onClick = onLaunchMock,
                            colors = ButtonDefaults.buttonColors(containerColor = ExecGold, contentColor = ExecCharcoal),
                            modifier = Modifier.weight(1f),
                        ) { Text("240m Scaled Exam", fontWeight = FontWeight.Bold, fontSize = 12.sp) }
                        OutlinedButton(
                            onClick = onLaunchPunisher,
                            modifier = Modifier.weight(1f),
                        ) { Text("Weakest Punisher", color = ExecSoftGold, fontSize = 12.sp) }
                    }
                }
            }
        }

        item {
            OutlinedTextField(
                value = query,
                onValueChange = {
                    query = it
                    hits = container.repository.searchAll(it)
                },
                label = { Text("FTS5 Search (BIA, SABSA, EA, KRI, SLE/ALE, Nth-Party...)", fontSize = 12.sp) },
                singleLine = true,
                modifier = Modifier.fillMaxWidth(),
            )
        }

        if (hits.isNotEmpty()) {
            items(hits.take(8)) { h ->
                Card(
                    colors = CardDefaults.cardColors(containerColor = ExecNavy),
                    modifier = Modifier.fillMaxWidth().clickable {
                        when (h.entityType) {
                            "lesson" -> onNavigateTab(1)
                            "lab" -> onNavigateTab(2)
                            "question" -> onNavigateTab(3)
                            else -> onNavigateTab(4)
                        }
                    },
                ) {
                    Column(Modifier.padding(10.dp)) {
                        Text("[${h.entityType.uppercase()}] ${h.title}", color = ExecGold, fontSize = 13.sp, fontWeight = FontWeight.SemiBold)
                        Text(h.snippet, color = ExecMuted, fontSize = 12.sp, maxLines = 2)
                    }
                }
            }
        }

        item {
            Text("2026 CISM DOMAIN WEIGHTS (18 / 20 / 33 / 29)", color = ExecGold, fontFamily = FontFamily.Monospace, fontSize = 12.sp, fontWeight = FontWeight.Bold)
        }

        items(mastery) { m ->
            Card(
                colors = CardDefaults.cardColors(containerColor = ExecNavy),
                modifier = Modifier.fillMaxWidth().clickable { onNavigateTab(1) },
                shape = RoundedCornerShape(10.dp),
            ) {
                Column(Modifier.padding(12.dp)) {
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                        Text("${m.domain.code}: ${m.domain.name}", color = ExecIvory, fontFamily = FontFamily.Serif, fontWeight = FontWeight.Bold, fontSize = 14.sp, modifier = Modifier.weight(1f))
                        Text("${m.domain.weightPct}%", color = ExecGold, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 14.sp)
                    }
                    Spacer(Modifier.height(4.dp))
                    Text(m.domain.summary, color = ExecMuted, fontSize = 12.sp, maxLines = 2)
                    Spacer(Modifier.height(8.dp))
                    LinearProgressIndicator(
                        progress = { (m.accuracyPct / 100f).coerceIn(0f, 1f) },
                        modifier = Modifier.fillMaxWidth().height(6.dp),
                        color = if (m.accuracyPct >= 85) ExecEmerald else ExecGold,
                        trackColor = ExecCharcoal,
                    )
                    Spacer(Modifier.height(4.dp))
                    Text("Attempted ${m.attempted}/${m.totalQuestions} • Mastery ${m.accuracyPct}%", color = ExecMuted, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
                }
            }
        }
    }
}

@Composable
private fun BoardMetric(label: String, value: String, color: androidx.compose.ui.graphics.Color, modifier: Modifier) {
    Column(
        modifier = modifier
            .background(ExecCharcoal, RoundedCornerShape(8.dp))
            .border(1.dp, color.copy(alpha = 0.4f), RoundedCornerShape(8.dp))
            .padding(vertical = 8.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Text(value, color = color, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 16.sp)
        Text(label, color = ExecMuted, fontFamily = FontFamily.Monospace, fontSize = 9.sp)
    }
}
