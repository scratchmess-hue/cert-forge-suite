package com.certforge.ccnpnexus.ui.screens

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
import com.certforge.ccnpnexus.di.CcnpContainer
import com.certforge.ccnpnexus.model.SearchResultItem
import com.certforge.ccnpnexus.ui.theme.*

@Composable
fun TracksDashboardScreen(
    container: CcnpContainer,
    onNavigateTab: (Int) -> Unit,
    onSelectTrackExam: (String) -> Unit,
    onLaunchPunisher: () -> Unit,
) {
    val meta = remember { container.repository.getMeta() }
    val mastery = remember { container.repository.getDomainMastery() }
    val dueCards = remember { container.repository.getDueFlashcardCount() }
    val papers = remember { container.repository.getPaperCodes() }
    var q by remember { mutableStateOf("") }
    var hits by remember { mutableStateOf<List<SearchResultItem>>(emptyList()) }

    LazyColumn(
        modifier = Modifier.fillMaxSize().background(TermBg).padding(horizontal = 14.dp),
        contentPadding = PaddingValues(vertical = 12.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        item {
            Card(
                colors = CardDefaults.cardColors(containerColor = TermCard),
                modifier = Modifier.fillMaxWidth().border(1.5.dp, CiscoCobalt, RoundedCornerShape(14.dp)),
                shape = RoundedCornerShape(14.dp),
            ) {
                Column(Modifier.padding(14.dp)) {
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween, verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Text("CCNP NEXUS // 2026 UNIFIED 8-TRACK TERMINAL", color = TermEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold)
                            Text("Cisco CCNP All-Active-Papers Suite", color = TermText, fontSize = 18.sp, fontWeight = FontWeight.Bold)
                        }
                        Surface(color = CiscoCobalt.copy(alpha = 0.25f), shape = RoundedCornerShape(8.dp)) {
                            Text("${papers.size} PAPERS", color = CiscoSky, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold, modifier = Modifier.padding(horizontal = 8.dp, vertical = 4.dp))
                        }
                    }
                    Spacer(Modifier.height(6.dp))
                    Text("Core 120m / Concentration 90m • Scaled 300–1000 (~825 Pass) • Feb/Mar 2026 EOL Retired Papers Excluded", color = TermMuted, fontSize = 11.sp)
                    Spacer(Modifier.height(10.dp))
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        TermStat("VERIFIED Qs", meta["total_questions"] ?: "168", CiscoSky, Modifier.weight(1f))
                        TermStat("CLI LABS", meta["total_labs"] ?: "44", TermEmerald, Modifier.weight(1f))
                        TermStat("FSRS DUE", dueCards.toString(), PacketOrange, Modifier.weight(1f))
                        TermStat("CRAM", meta["total_cram_items"] ?: "66", TermText, Modifier.weight(1f))
                    }
                    Spacer(Modifier.height(10.dp))
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Button(
                            onClick = { onNavigateTab(3) },
                            colors = ButtonDefaults.buttonColors(containerColor = CiscoCobalt, contentColor = TermText),
                            modifier = Modifier.weight(1f),
                        ) { Text("Per-Paper Mock", fontSize = 12.sp, fontWeight = FontWeight.Bold) }
                        Button(
                            onClick = onLaunchPunisher,
                            colors = ButtonDefaults.buttonColors(containerColor = TermEmerald, contentColor = TermBg),
                            modifier = Modifier.weight(1f),
                        ) { Text("Punisher 95%", fontSize = 12.sp, fontWeight = FontWeight.Bold) }
                    }
                }
            }
        }

        item {
            OutlinedTextField(
                value = q,
                onValueChange = { q = it; hits = container.repository.searchAll(it) },
                label = { Text("FTS5 Search (ENCOR, WLCOR, AUTOCOR, DCAI, OSPF, BGP, VXLAN...)", fontSize = 11.sp) },
                singleLine = true,
                modifier = Modifier.fillMaxWidth(),
            )
        }

        if (hits.isNotEmpty()) {
            items(hits.take(8)) { h ->
                Card(
                    colors = CardDefaults.cardColors(containerColor = TermSurface),
                    modifier = Modifier.fillMaxWidth().clickable {
                        when (h.entityType) { "lesson" -> onNavigateTab(1); "lab" -> onNavigateTab(2); "question" -> onNavigateTab(3); else -> onNavigateTab(4) }
                    },
                ) {
                    Column(Modifier.padding(10.dp)) {
                        Text("[${h.entityType.uppercase()}] ${h.title}", color = CiscoSky, fontSize = 13.sp, fontWeight = FontWeight.SemiBold)
                        Text(h.snippet, color = TermMuted, fontSize = 12.sp, maxLines = 2)
                    }
                }
            }
        }

        item {
            Text("ALL 8 ACTIVE 2026 CCNP TRACKS (TAP TRACK TO LAUNCH PAPER EXAM)", color = TermEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold)
        }

        items(mastery) { m ->
            Card(
                colors = CardDefaults.cardColors(containerColor = TermSurface),
                modifier = Modifier.fillMaxWidth().clickable { onSelectTrackExam(m.domain.id) },
                shape = RoundedCornerShape(10.dp),
            ) {
                Column(Modifier.padding(12.dp)) {
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                        Text("${m.domain.code}: ${m.domain.name}", color = TermText, fontWeight = FontWeight.Bold, fontSize = 14.sp, modifier = Modifier.weight(1f))
                        Text("${m.totalQuestions} Qs", color = CiscoSky, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                    }
                    Spacer(Modifier.height(4.dp))
                    Text(m.domain.summary, color = TermMuted, fontSize = 11.sp, maxLines = 2)
                    Spacer(Modifier.height(6.dp))
                    LinearProgressIndicator(
                        progress = { (m.accuracyPct / 100f).coerceIn(0f, 1f) },
                        modifier = Modifier.fillMaxWidth().height(6.dp),
                        color = if (m.accuracyPct >= 85) TermEmerald else CiscoSky,
                        trackColor = TermBg,
                    )
                    Spacer(Modifier.height(4.dp))
                    Text("Attempted ${m.attempted}/${m.totalQuestions} • Mastery ${m.accuracyPct}%", color = TermMuted, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
                }
            }
        }
    }
}

@Composable
private fun TermStat(label: String, value: String, accent: androidx.compose.ui.graphics.Color, modifier: Modifier) {
    Column(
        modifier = modifier.background(TermBg, RoundedCornerShape(8.dp)).border(1.dp, accent.copy(alpha = 0.4f), RoundedCornerShape(8.dp)).padding(vertical = 8.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Text(value, color = accent, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 16.sp)
        Text(label, color = TermMuted, fontFamily = FontFamily.Monospace, fontSize = 9.sp)
    }
}
