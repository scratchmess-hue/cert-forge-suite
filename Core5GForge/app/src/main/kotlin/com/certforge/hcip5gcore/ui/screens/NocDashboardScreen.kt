package com.certforge.hcip5gcore.ui.screens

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
import com.certforge.hcip5gcore.di.Core5GContainer
import com.certforge.hcip5gcore.model.DomainMastery
import com.certforge.hcip5gcore.model.SearchResultItem
import com.certforge.hcip5gcore.ui.theme.*

@Composable
fun NocDashboardScreen(
    container: Core5GContainer,
    onNavigateTab: (Int) -> Unit,
    onLaunchPunisher: () -> Unit,
    onLaunchMockExam: () -> Unit,
) {
    val meta = remember { container.repository.getMeta() }
    val mastery = remember { container.repository.getDomainMastery() }
    val dueCards = remember { container.repository.getDueFlashcardCount() }
    var searchQuery by remember { mutableStateOf("") }
    var searchResults by remember { mutableStateOf<List<SearchResultItem>>(emptyList()) }

    LazyColumn(
        modifier = Modifier.fillMaxSize().background(NocSlateBg).padding(horizontal = 14.dp),
        contentPadding = PaddingValues(vertical = 12.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        item {
            Card(
                colors = CardDefaults.cardColors(containerColor = NocCard),
                shape = RoundedCornerShape(14.dp),
                modifier = Modifier.fillMaxWidth().border(1.dp, SignalCyan.copy(alpha = 0.45f), RoundedCornerShape(14.dp)),
            ) {
                Column(Modifier.padding(14.dp)) {
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween, verticalAlignment = Alignment.CenterVertically) {
                        Column {
                            Text("CORE5GFORGE // NOC WAR ROOM", color = SignalCyan, fontFamily = FontFamily.Monospace, fontSize = 12.sp, fontWeight = FontWeight.Bold)
                            Text("Huawei HCIP-5G-Core (H35-651 V1.0)", color = NocTextPrimary, fontSize = 18.sp, fontWeight = FontWeight.Bold)
                        }
                        Surface(color = SignalEmerald.copy(alpha = 0.18f), shape = RoundedCornerShape(8.dp)) {
                            Text("OFFLINE", color = SignalEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold, modifier = Modifier.padding(horizontal = 8.dp, vertical = 4.dp))
                        }
                    }
                    Spacer(Modifier.height(8.dp))
                    Text("Exam Parity: 90 min • 600/1000 Pass • 60 Items (MCQ / Multi / T-F / Drag-Drop / MML)", color = NocTextMuted, fontSize = 12.sp)
                    Spacer(Modifier.height(10.dp))
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        StatBadge("QUESTIONS", meta["total_questions"] ?: "125", SignalCyan, Modifier.weight(1f))
                        StatBadge("MML LABS", meta["total_labs"] ?: "25", SignalAmber, Modifier.weight(1f))
                        StatBadge("FSRS DUE", dueCards.toString(), SignalEmerald, Modifier.weight(1f))
                        StatBadge("CRAM", meta["total_cram_items"] ?: "60", NocTextPrimary, Modifier.weight(1f))
                    }
                    Spacer(Modifier.height(12.dp))
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Button(
                            onClick = onLaunchMockExam,
                            colors = ButtonDefaults.buttonColors(containerColor = SignalCyan, contentColor = NocSlateBg),
                            modifier = Modifier.weight(1f),
                        ) { Text("90m Mock Exam", fontWeight = FontWeight.Bold, fontSize = 12.sp) }
                        Button(
                            onClick = onLaunchPunisher,
                            colors = ButtonDefaults.buttonColors(containerColor = SignalAmber, contentColor = NocSlateBg),
                            modifier = Modifier.weight(1f),
                        ) { Text("Weakest Punisher", fontWeight = FontWeight.Bold, fontSize = 12.sp) }
                    }
                }
            }
        }

        item {
            OutlinedTextField(
                value = searchQuery,
                onValueChange = {
                    searchQuery = it
                    searchResults = container.repository.searchAll(it)
                },
                label = { Text("FTS5 Offline Search (MML, 5QI, PFCP, NRF, Cause Codes...)", fontSize = 12.sp) },
                singleLine = true,
                modifier = Modifier.fillMaxWidth(),
            )
        }

        if (searchResults.isNotEmpty()) {
            item { Text("FTS5 Search Hits (${searchResults.size})", color = SignalCyan, fontFamily = FontFamily.Monospace, fontSize = 12.sp, fontWeight = FontWeight.Bold) }
            items(searchResults.take(10)) { hit ->
                Card(
                    colors = CardDefaults.cardColors(containerColor = NocSurface),
                    modifier = Modifier.fillMaxWidth().clickable {
                        when (hit.entityType) {
                            "lesson" -> onNavigateTab(1)
                            "lab" -> onNavigateTab(2)
                            "question" -> onNavigateTab(3)
                            else -> onNavigateTab(4)
                        }
                    },
                ) {
                    Column(Modifier.padding(10.dp)) {
                        Text("[${hit.entityType.uppercase()}] ${hit.title}", color = SignalAmber, fontSize = 13.sp, fontWeight = FontWeight.SemiBold)
                        Text(hit.snippet, color = NocTextMuted, fontSize = 12.sp, maxLines = 2)
                    }
                }
            }
        }

        item {
            Text("H35-651 V1.0 BLUEPRINT WEIGHTS & MASTERY", color = SignalCyan, fontFamily = FontFamily.Monospace, fontSize = 12.sp, fontWeight = FontWeight.Bold)
        }

        items(mastery) { m ->
            DomainMasteryCard(m, onClick = { onNavigateTab(1) })
        }

        item {
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedButton(onClick = { onNavigateTab(2) }, modifier = Modifier.weight(1f)) {
                    Text("MML Terminal Lab", fontSize = 12.sp)
                }
                OutlinedButton(onClick = { onNavigateTab(4) }, modifier = Modifier.weight(1f)) {
                    Text("5QI / SUCI / Vault", fontSize = 12.sp)
                }
            }
        }
    }
}

@Composable
private fun StatBadge(label: String, value: String, accent: androidx.compose.ui.graphics.Color, modifier: Modifier = Modifier) {
    Column(
        modifier = modifier
            .background(NocSlateBg, RoundedCornerShape(8.dp))
            .border(1.dp, accent.copy(alpha = 0.35f), RoundedCornerShape(8.dp))
            .padding(vertical = 8.dp, horizontal = 6.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Text(value, color = accent, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 16.sp)
        Text(label, color = NocTextMuted, fontFamily = FontFamily.Monospace, fontSize = 9.sp)
    }
}

@Composable
private fun DomainMasteryCard(m: DomainMastery, onClick: () -> Unit) {
    Card(
        colors = CardDefaults.cardColors(containerColor = NocSurface),
        modifier = Modifier.fillMaxWidth().clickable(onClick = onClick),
        shape = RoundedCornerShape(10.dp),
    ) {
        Column(Modifier.padding(12.dp)) {
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                Text("${m.domain.code}: ${m.domain.name}", color = NocTextPrimary, fontWeight = FontWeight.SemiBold, fontSize = 13.sp, modifier = Modifier.weight(1f))
                Text("${m.domain.weightPct}%", color = SignalAmber, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 13.sp)
            }
            Spacer(Modifier.height(4.dp))
            Text(m.domain.summary, color = NocTextMuted, fontSize = 11.sp, maxLines = 2)
            Spacer(Modifier.height(8.dp))
            LinearProgressIndicator(
                progress = { (m.accuracyPct / 100f).coerceIn(0f, 1f) },
                modifier = Modifier.fillMaxWidth().height(6.dp),
                color = if (m.accuracyPct >= 85) SignalEmerald else SignalCyan,
                trackColor = NocSlateBg,
            )
            Spacer(Modifier.height(4.dp))
            Text(
                "Attempted ${m.attempted}/${m.totalQuestions} • Mastery ${m.accuracyPct}%",
                color = NocTextMuted,
                fontFamily = FontFamily.Monospace,
                fontSize = 10.sp,
            )
        }
    }
}
