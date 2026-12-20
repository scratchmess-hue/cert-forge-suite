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
import com.certforge.gcpagentic.engine.AgenticEconWorkbench
import com.certforge.gcpagentic.engine.FsrsRating
import com.certforge.gcpagentic.model.ImportSummary
import com.certforge.gcpagentic.ui.theme.*

@Composable
fun EconVaultScreen(
    container: AgenticContainer,
    lastImport: ImportSummary?,
    onLaunchFileImport: () -> Unit,
) {
    val cs = MaterialTheme.colorScheme
    var subTab by remember { mutableIntStateOf(0) }
    val tabs = listOf("Econ & RAG", "FSRS Cards", "Decision Matrix", "Cram Vault", "Import")

    Column(Modifier.fillMaxSize().background(cs.background).padding(horizontal = 12.dp, vertical = 8.dp)) {
        Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            tabs.forEachIndexed { idx, lbl -> FilterChip(selected = subTab == idx, onClick = { subTab = idx }, label = { Text(lbl, fontSize = 11.sp) }) }
        }
        Spacer(Modifier.height(8.dp))
        when (subTab) {
            0 -> EconRagWorkbenchPane()
            1 -> AgenticFsrsPane(container)
            2 -> AgenticCheatsheetsPane(container)
            3 -> AgenticCramPane(container)
            else -> AgenticImportPane(lastImport, onLaunchFileImport)
        }
    }
}

@Composable
private fun EconRagWorkbenchPane() {
    val cs = MaterialTheme.colorScheme
    var basePrompt by remember { mutableStateOf("4000") }
    var turns by remember { mutableStateOf("6") }
    var toolPayload by remember { mutableStateOf("2500") }
    var fanOut by remember { mutableStateOf("2") }
    var ttft by remember { mutableStateOf("350") }
    var rtt by remember { mutableStateOf("220") }

    var relVec by remember { mutableStateOf("1,0,1,1,0") }
    var totalRel by remember { mutableStateOf("4") }
    var grounded by remember { mutableStateOf("9") }
    var claims by remember { mutableStateOf("10") }

    val wf = AgenticEconWorkbench.computeContextWaterfall(
        basePromptTokens = basePrompt.toIntOrNull() ?: 4000,
        toolTurns = turns.toIntOrNull() ?: 6,
        avgToolPayloadTokens = toolPayload.toIntOrNull() ?: 2500,
        outputTokensPerTurn = 400,
        parallelFanOut = fanOut.toIntOrNull() ?: 2,
        ttftMs = ttft.toIntOrNull() ?: 350,
        toolRttMs = rtt.toIntOrNull() ?: 220,
    )
    val parsedRel = relVec.split(',').mapNotNull { it.trim().toIntOrNull() }.ifEmpty { listOf(1, 0, 1) }
    val rag = AgenticEconWorkbench.computeRagMetrics(parsedRel, totalRel.toIntOrNull() ?: 4, grounded.toIntOrNull() ?: 9, claims.toIntOrNull() ?: 10)

    LazyColumn(verticalArrangement = Arrangement.spacedBy(10.dp)) {
        item {
            Card(colors = CardDefaults.cardColors(containerColor = cs.surface), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    Text("1. CONTEXT-WINDOW COST & LATENCY WATERFALL", color = cs.secondary, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(basePrompt, { basePrompt = it }, label = { Text("Prompt Tok") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(turns, { turns = it }, label = { Text("Turns") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(fanOut, { fanOut = it }, label = { Text("Fan-Out") }, modifier = Modifier.weight(1f), singleLine = true)
                    }
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(toolPayload, { toolPayload = it }, label = { Text("Tool JSON Tok") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(ttft, { ttft = it }, label = { Text("TTFT ms") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(rtt, { rtt = it }, label = { Text("Tool RTT ms") }, modifier = Modifier.weight(1f), singleLine = true)
                    }
                    Text("Session Tokens: ${wf.totalTokensPerSession} | E2E Latency: ${wf.e2eLatencyMs}ms | Est $/1k runs: $${"%.2f".format(wf.costPer1kSessionsUsd)}", color = cs.primary, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                    Text(wf.contextRotRisk, color = if (wf.contextRotRisk.startsWith("CRITICAL")) CloudRed else CloudGreen, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                    Text(wf.recommendation, color = cs.onSurfaceVariant, fontSize = 11.sp)
                }
            }
        }
        item {
            Card(colors = CardDefaults.cardColors(containerColor = cs.surface), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    Text("2. RAG EVALUATION SIMULATOR (P@k / R@k / MRR / NDCG / FAITHFULNESS)", color = cs.secondary, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                    OutlinedTextField(relVec, { relVec = it }, label = { Text("Top-k Relevance (1=rel, 0=irrel, e.g. 1,0,1,1,0)") }, modifier = Modifier.fillMaxWidth(), singleLine = true)
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(totalRel, { totalRel = it }, label = { Text("Total Rel") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(grounded, { grounded = it }, label = { Text("Grounded") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(claims, { claims = it }, label = { Text("Claims") }, modifier = Modifier.weight(1f), singleLine = true)
                    }
                    Text("P@k=${"%.2f".format(rag.precisionAtK)} | R@k=${"%.2f".format(rag.recallAtK)} | MRR=${"%.2f".format(rag.mrr)} | NDCG=${"%.2f".format(rag.ndcgAtK)} | Faith=${"%.0f".format(rag.faithfulness * 100)}%", color = CloudGreen, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                    Text(rag.verdict, color = cs.onSurface, fontSize = 12.sp)
                }
            }
        }
        item {
            Text("3. AGENT RUNTIME vs CLOUD RUN vs GKE COMPARATOR", color = cs.secondary, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
        }
        items(AgenticEconWorkbench.runtimeComparisons) { cmp ->
            Card(colors = CardDefaults.cardColors(containerColor = cs.surface), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) {
                    Text(cmp.workload, color = cs.onSurface, fontWeight = FontWeight.Bold, fontSize = 13.sp)
                    Text("WINNER: ${cmp.winner}", color = CloudTeal, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                    Text("• Agent Runtime: ${cmp.agentRuntimeFit}", color = cs.onSurfaceVariant, fontSize = 11.sp)
                    Text("• Cloud Run: ${cmp.cloudRunFit}", color = cs.onSurfaceVariant, fontSize = 11.sp)
                    Text("• GKE: ${cmp.gkeFit}", color = cs.onSurfaceVariant, fontSize = 11.sp)
                    Text(cmp.examRule, color = CloudAmber, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                }
            }
        }
    }
}

@Composable
private fun AgenticFsrsPane(container: AgenticContainer) {
    val cs = MaterialTheme.colorScheme
    val decks = remember { listOf("ALL") + container.repository.getDeckNames() }
    var deck by remember { mutableStateOf("ALL") }
    val cards = remember(deck) { container.repository.getFlashcards(deck) }
    var idx by remember(deck) { mutableIntStateOf(0) }
    var flipped by remember(deck, idx) { mutableStateOf(false) }

    Column(Modifier.fillMaxSize()) {
        Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            decks.forEach { d -> FilterChip(selected = deck == d, onClick = { deck = d; idx = 0 }, label = { Text(d, fontSize = 10.sp) }) }
        }
        Spacer(Modifier.height(8.dp))
        if (cards.isEmpty()) return
        val card = cards[idx.coerceIn(0, cards.lastIndex)]
        val state = remember(card.id, idx) { container.repository.getFsrsState(card.id) }
        val now = System.currentTimeMillis()
        Card(
            colors = CardDefaults.cardColors(containerColor = cs.surface),
            modifier = Modifier.fillMaxWidth().weight(1f).border(1.5.dp, cs.secondary.copy(alpha = 0.6f), RoundedCornerShape(14.dp)).clickable { flipped = !flipped },
            shape = RoundedCornerShape(14.dp),
        ) {
            Column(Modifier.fillMaxSize().padding(16.dp), verticalArrangement = Arrangement.SpaceBetween) {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                    Text("${card.deckName} • ${card.cardType}", color = cs.secondary, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                    Text("${idx + 1}/${cards.size} • Reps:${state.reps}", color = cs.primary, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                }
                Column(Modifier.weight(1f), verticalArrangement = Arrangement.Center) {
                    Text(if (!flipped) "PROMPT (Tap to Flip)" else "VERIFIED SPEC", color = cs.onSurfaceVariant, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
                    Spacer(Modifier.height(8.dp))
                    Text(if (!flipped) card.front else card.back, color = if (!flipped) cs.onSurface else CloudGreen, fontSize = 15.sp, lineHeight = 22.sp)
                }
                Text("FSRS Stability: ${"%.1f".format(state.stability)}d • Diff: ${"%.1f".format(state.difficulty)}", color = cs.onSurfaceVariant, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
            }
        }
        Spacer(Modifier.height(8.dp))
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            FsrsRating.entries.forEach { r ->
                Button(
                    onClick = {
                        container.repository.saveFsrsState(container.fsrsEngine.schedule(state, r, System.currentTimeMillis()))
                        flipped = false; idx = (idx + 1) % cards.size
                    },
                    modifier = Modifier.weight(1f),
                    contentPadding = PaddingValues(vertical = 8.dp, horizontal = 2.dp),
                ) {
                    Column(horizontalAlignment = Alignment.CenterHorizontally) {
                        Text(r.label, fontSize = 11.sp, fontWeight = FontWeight.Bold)
                        Text(container.fsrsEngine.previewIntervalLabel(state, r, now), fontFamily = FontFamily.Monospace, fontSize = 9.sp)
                    }
                }
            }
        }
    }
}

@Composable
private fun AgenticCheatsheetsPane(container: AgenticContainer) {
    val cs = MaterialTheme.colorScheme
    val sheets = remember { container.repository.getCheatsheets() }
    var filter by remember { mutableStateOf("") }
    Column(Modifier.fillMaxSize()) {
        OutlinedTextField(filter, { filter = it }, label = { Text("Search Decision Matrices (MCP, A2A, Memory, Security)...") }, singleLine = true, modifier = Modifier.fillMaxWidth())
        Spacer(Modifier.height(8.dp))
        val vis = sheets.filter { filter.isBlank() || it.title.contains(filter, true) || it.rows.any { r -> r.any { c -> c.contains(filter, true) } } }
        LazyColumn(verticalArrangement = Arrangement.spacedBy(10.dp)) {
            items(vis) { sh ->
                Card(colors = CardDefaults.cardColors(containerColor = cs.surface), modifier = Modifier.fillMaxWidth()) {
                    Column(Modifier.padding(12.dp)) {
                        Text("${sh.category} • ${sh.title}", color = cs.primary, fontWeight = FontWeight.Bold, fontSize = 14.sp)
                        Spacer(Modifier.height(6.dp))
                        Row(Modifier.horizontalScroll(rememberScrollState())) {
                            Column {
                                if (sh.headers.isNotEmpty()) {
                                    Row(Modifier.background(cs.surfaceVariant).padding(6.dp)) {
                                        sh.headers.forEach { h -> Text(h, color = cs.secondary, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp, modifier = Modifier.width(135.dp).padding(end = 6.dp)) }
                                    }
                                }
                                sh.rows.forEachIndexed { ri, row ->
                                    Row(Modifier.background(if (ri % 2 == 0) cs.background else cs.surface).padding(6.dp)) {
                                        row.forEach { cell -> Text(cell, color = cs.onSurface, fontSize = 11.sp, modifier = Modifier.width(135.dp).padding(end = 6.dp)) }
                                    }
                                }
                            }
                        }
                        if (sh.notesMd.isNotBlank()) {
                            Spacer(Modifier.height(6.dp))
                            Text(sh.notesMd, color = cs.onSurfaceVariant, fontSize = 11.sp)
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun AgenticCramPane(container: AgenticContainer) {
    val cs = MaterialTheme.colorScheme
    var cat by remember { mutableStateOf("ALL") }
    val cats = listOf("ALL", "EXAM_TRAP", "MUST_MEMORIZE", "MNEMONIC", "VENDOR_MINDSET", "DELTA_2026")
    val list = remember(cat) { container.repository.getCramVault(cat) }
    Column(Modifier.fillMaxSize()) {
        Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            cats.forEach { c -> FilterChip(selected = cat == c, onClick = { cat = c }, label = { Text(c.replace('_', ' '), fontSize = 10.sp) }) }
        }
        Spacer(Modifier.height(8.dp))
        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            items(list) { cv ->
                Card(colors = CardDefaults.cardColors(containerColor = cs.surface), modifier = Modifier.fillMaxWidth().border(1.dp, if (cv.is2026Delta) CloudTeal else cs.surfaceVariant, RoundedCornerShape(10.dp))) {
                    Column(Modifier.padding(12.dp)) {
                        Text("[${cv.category}] #${cv.rankOrder} • ${cv.title}", color = if (cv.category == "EXAM_TRAP") CloudRed else cs.primary, fontWeight = FontWeight.Bold, fontSize = 13.sp)
                        Spacer(Modifier.height(4.dp))
                        Text(cv.bodyMd, color = cs.onSurface, fontSize = 12.sp, lineHeight = 18.sp)
                        if (cv.mnemonic.isNotBlank()) {
                            Spacer(Modifier.height(4.dp))
                            Text("Architect Rule: ${cv.mnemonic}", color = cs.secondary, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun AgenticImportPane(lastImport: ImportSummary?, onLaunchFileImport: () -> Unit) {
    val cs = MaterialTheme.colorScheme
    Card(colors = CardDefaults.cardColors(containerColor = cs.surface), modifier = Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
            Text("OFFLINE BANK IMPORTER (ZERO INTERNET)", color = cs.secondary, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 13.sp)
            Text("Import local JSON (bank_schema_v1), CSV, Markdown Q&A, Anki .apkg, or plain-text PDFs directly into offline SQLite via Android SAF.", color = cs.onSurface, fontSize = 13.sp)
            Button(onClick = onLaunchFileImport, modifier = Modifier.fillMaxWidth()) { Text("Select Local Bank File (SAF)", fontWeight = FontWeight.Bold) }
            if (lastImport != null) {
                Text("Imported (${lastImport.format}): +${lastImport.questionsImported} questions, +${lastImport.flashcardsImported} flashcards.", color = CloudGreen, fontFamily = FontFamily.Monospace, fontSize = 12.sp)
            }
        }
    }
}
