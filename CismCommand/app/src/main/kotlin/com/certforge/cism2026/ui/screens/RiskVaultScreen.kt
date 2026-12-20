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
import com.certforge.cism2026.engine.FsrsRating
import com.certforge.cism2026.engine.IsacaMindsetEngine
import com.certforge.cism2026.engine.RiskBiaCalculator
import com.certforge.cism2026.model.ImportSummary
import com.certforge.cism2026.ui.components.BiaTimelineCanvas
import com.certforge.cism2026.ui.theme.*
import kotlin.math.roundToLong

@Composable
fun RiskVaultScreen(
    container: CismContainer,
    lastImport: ImportSummary?,
    onLaunchFileImport: () -> Unit,
) {
    var subTab by remember { mutableIntStateOf(0) }
    val tabs = listOf("Risk & BIA", "Mgr vs Tech", "FSRS Cards", "Cheatsheets", "Cram Vault", "Import")

    Column(Modifier.fillMaxSize().background(ExecCharcoal).padding(horizontal = 12.dp, vertical = 8.dp)) {
        Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            tabs.forEachIndexed { idx, lbl ->
                FilterChip(selected = subTab == idx, onClick = { subTab = idx }, label = { Text(lbl, fontSize = 11.sp) })
            }
        }
        Spacer(Modifier.height(8.dp))
        when (subTab) {
            0 -> RiskBiaMathPane()
            1 -> ManagerVsTechPane()
            2 -> CismFsrsPane(container)
            3 -> CismCheatsheetsPane(container)
            4 -> CismCramPane(container)
            else -> CismImportPane(lastImport, onLaunchFileImport)
        }
    }
}

@Composable
private fun RiskBiaMathPane() {
    var av by remember { mutableStateOf("2000000") }
    var ef1 by remember { mutableStateOf("0.40") }
    var aro1 by remember { mutableStateOf("0.50") }
    var ef2 by remember { mutableStateOf("0.15") }
    var aro2 by remember { mutableStateOf("0.20") }
    var acs by remember { mutableStateOf("120000") }

    var rpo by remember { mutableStateOf("2") }
    var rto by remember { mutableStateOf("6") }
    var wrt by remember { mutableStateOf("4") }
    var mtd by remember { mutableStateOf("12") }

    var drillIdx by remember { mutableIntStateOf(0) }
    var drillPick by remember { mutableStateOf<String?>(null) }

    val risk = RiskBiaCalculator.computeRiskRoi(
        av.toDoubleOrNull() ?: 0.0,
        ef1.toDoubleOrNull() ?: 0.0,
        aro1.toDoubleOrNull() ?: 0.0,
        ef2.toDoubleOrNull() ?: 0.0,
        aro2.toDoubleOrNull() ?: 0.0,
        acs.toDoubleOrNull() ?: 0.0,
    )
    val bia = RiskBiaCalculator.auditBiaTimeline(
        rpo.toDoubleOrNull() ?: 2.0,
        rto.toDoubleOrNull() ?: 6.0,
        wrt.toDoubleOrNull() ?: 4.0,
        mtd.toDoubleOrNull() ?: 12.0,
    )
    val drill = RiskBiaCalculator.metricDrills[drillIdx % RiskBiaCalculator.metricDrills.size]

    LazyColumn(verticalArrangement = Arrangement.spacedBy(10.dp)) {
        item {
            Card(colors = CardDefaults.cardColors(containerColor = ExecCard), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    Text("QUANTITATIVE RISK & SAFEGUARD ROI ENGINE", color = ExecGold, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(av, { av = it }, label = { Text("Asset Value $") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(acs, { acs = it }, label = { Text("Control Cost/yr $") }, modifier = Modifier.weight(1f), singleLine = true)
                    }
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(ef1, { ef1 = it }, label = { Text("EF Before") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(aro1, { aro1 = it }, label = { Text("ARO Before") }, modifier = Modifier.weight(1f), singleLine = true)
                    }
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(ef2, { ef2 = it }, label = { Text("EF After") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(aro2, { aro2 = it }, label = { Text("ARO After") }, modifier = Modifier.weight(1f), singleLine = true)
                    }
                    Text("SLE = $${risk.sle.roundToLong()} | ALE_before = $${risk.aleBefore.roundToLong()} | ALE_after = $${risk.aleAfter.roundToLong()}", color = ExecSoftGold, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                    Text(risk.executiveVerdict, color = if (risk.justified) ExecEmerald else ExecCrimson, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                }
            }
        }
        item {
            Card(colors = CardDefaults.cardColors(containerColor = ExecCard), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    Text("RTO / RPO / WRT / MTD TIMELINE BUILDER", color = ExecGold, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(rpo, { rpo = it }, label = { Text("RPO (h)") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(rto, { rto = it }, label = { Text("RTO (h)") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(wrt, { wrt = it }, label = { Text("WRT (h)") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(mtd, { mtd = it }, label = { Text("MTD (h)") }, modifier = Modifier.weight(1f), singleLine = true)
                    }
                    BiaTimelineCanvas(bia)
                }
            }
        }
        item {
            Card(colors = CardDefaults.cardColors(containerColor = ExecCard), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    Text("KRI vs KPI vs KGI CLASSIFIER DRILL (${drillIdx + 1}/${RiskBiaCalculator.metricDrills.size})", color = ExecGold, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                    Text(drill.statement, color = ExecIvory, fontSize = 13.sp, fontWeight = FontWeight.Medium)
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        listOf("KRI", "KPI", "KGI").forEach { t ->
                            Button(
                                onClick = { drillPick = t },
                                colors = ButtonDefaults.buttonColors(
                                    containerColor = when {
                                        drillPick == null -> ExecNavy
                                        t == drill.correctType -> ExecEmerald
                                        t == drillPick -> ExecCrimson
                                        else -> ExecNavy
                                    },
                                ),
                                modifier = Modifier.weight(1f),
                            ) { Text(t, fontWeight = FontWeight.Bold) }
                        }
                    }
                    if (drillPick != null) {
                        Text(drill.rationale, color = if (drillPick == drill.correctType) ExecEmerald else ExecSoftGold, fontSize = 12.sp)
                        OutlinedButton(onClick = { drillIdx = (drillIdx + 1) % RiskBiaCalculator.metricDrills.size; drillPick = null }) {
                            Text("Next Metric Drill ->")
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun ManagerVsTechPane() {
    LazyColumn(verticalArrangement = Arrangement.spacedBy(10.dp)) {
        item {
            Text("MANAGER vs. TECHNICIAN ELIMINATION DRILLS", color = ExecGold, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
            Text("Train yourself to reject knee-jerk technician fixes and pick the ISACA executive action.", color = ExecMuted, fontSize = 12.sp)
        }
        items(IsacaMindsetEngine.managerVsTechDrills) { c ->
            Card(colors = CardDefaults.cardColors(containerColor = ExecNavy), modifier = Modifier.fillMaxWidth().border(1.dp, ExecGold.copy(alpha = 0.4f), RoundedCornerShape(10.dp))) {
                Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    Text("${c.id}: ${c.scenario}", color = ExecIvory, fontWeight = FontWeight.Bold, fontSize = 13.sp)
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Column(Modifier.weight(1f).background(ExecCrimson.copy(alpha = 0.14f), RoundedCornerShape(8.dp)).padding(8.dp)) {
                            Text("TECHNICIAN TRAP (X)", color = ExecCrimson, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 10.sp)
                            Text(c.technicianTrap, color = ExecIvory, fontSize = 11.sp)
                        }
                        Column(Modifier.weight(1f).background(ExecEmerald.copy(alpha = 0.14f), RoundedCornerShape(8.dp)).padding(8.dp)) {
                            Text("ISACA MANAGER (OK)", color = ExecEmerald, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 10.sp)
                            Text(c.managerAnswer, color = ExecIvory, fontSize = 11.sp)
                        }
                    }
                    Text(c.isacaPrinciple, color = ExecSoftGold, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                }
            }
        }
    }
}

@Composable
private fun CismFsrsPane(container: CismContainer) {
    val decks = remember { listOf("ALL") + container.repository.getDeckNames() }
    var selectedDeck by remember { mutableStateOf("ALL") }
    val cards = remember(selectedDeck) { container.repository.getFlashcards(selectedDeck) }
    var idx by remember(selectedDeck) { mutableIntStateOf(0) }
    var flipped by remember(selectedDeck, idx) { mutableStateOf(false) }

    Column(Modifier.fillMaxSize()) {
        Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            decks.forEach { d -> FilterChip(selected = selectedDeck == d, onClick = { selectedDeck = d; idx = 0 }, label = { Text(d, fontSize = 10.sp) }) }
        }
        Spacer(Modifier.height(8.dp))
        if (cards.isEmpty()) return
        val card = cards[idx.coerceIn(0, cards.lastIndex)]
        val state = remember(card.id, idx) { container.repository.getFsrsState(card.id) }
        val now = System.currentTimeMillis()
        Card(
            colors = CardDefaults.cardColors(containerColor = ExecCard),
            modifier = Modifier.fillMaxWidth().weight(1f).border(1.5.dp, ExecGold.copy(alpha = 0.6f), RoundedCornerShape(14.dp)).clickable { flipped = !flipped },
            shape = RoundedCornerShape(14.dp),
        ) {
            Column(Modifier.fillMaxSize().padding(16.dp), verticalArrangement = Arrangement.SpaceBetween) {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                    Text("${card.deckName} • ${card.cardType}", color = ExecGold, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                    Text("${idx + 1}/${cards.size} • Reps:${state.reps}", color = ExecSoftGold, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                }
                Column(Modifier.weight(1f), verticalArrangement = Arrangement.Center) {
                    Text(if (!flipped) "EXECUTIVE PROMPT (Tap to Flip)" else "ISACA VERIFIED ANSWER", color = ExecMuted, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
                    Spacer(Modifier.height(8.dp))
                    Text(if (!flipped) card.front else card.back, color = if (!flipped) ExecIvory else ExecEmerald, fontSize = 16.sp, lineHeight = 23.sp)
                }
                Text("FSRS Stability: ${"%.1f".format(state.stability)}d • Diff: ${"%.1f".format(state.difficulty)}", color = ExecMuted, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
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
private fun CismCheatsheetsPane(container: CismContainer) {
    val sheets = remember { container.repository.getCheatsheets() }
    var filter by remember { mutableStateOf("") }
    Column(Modifier.fillMaxSize()) {
        OutlinedTextField(filter, { filter = it }, label = { Text("Search Golden Rules / BIA / Roles / 2026 ECO...") }, singleLine = true, modifier = Modifier.fillMaxWidth())
        Spacer(Modifier.height(8.dp))
        val vis = sheets.filter { filter.isBlank() || it.title.contains(filter, true) || it.notesMd.contains(filter, true) || it.rows.any { r -> r.any { c -> c.contains(filter, true) } } }
        LazyColumn(verticalArrangement = Arrangement.spacedBy(10.dp)) {
            items(vis) { cs ->
                Card(colors = CardDefaults.cardColors(containerColor = ExecNavy), modifier = Modifier.fillMaxWidth()) {
                    Column(Modifier.padding(12.dp)) {
                        Text("${cs.category} • ${cs.title}", color = ExecGold, fontFamily = FontFamily.Serif, fontWeight = FontWeight.Bold, fontSize = 15.sp)
                        Spacer(Modifier.height(6.dp))
                        if (cs.headers.isNotEmpty()) {
                            Row(Modifier.horizontalScroll(rememberScrollState())) {
                                Column {
                                    Row(Modifier.background(ExecCard).padding(6.dp)) {
                                        cs.headers.forEach { h -> Text(h, color = ExecGold, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp, modifier = Modifier.width(135.dp).padding(end = 6.dp)) }
                                    }
                                    cs.rows.forEachIndexed { ri, row ->
                                        Row(Modifier.background(if (ri % 2 == 0) ExecCharcoal else ExecNavy).padding(6.dp)) {
                                            row.forEach { cell -> Text(cell, color = ExecIvory, fontSize = 11.sp, modifier = Modifier.width(135.dp).padding(end = 6.dp)) }
                                        }
                                    }
                                }
                            }
                        }
                        if (cs.notesMd.isNotBlank()) {
                            Spacer(Modifier.height(6.dp))
                            Text(cs.notesMd, color = ExecMuted, fontSize = 11.sp)
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun CismCramPane(container: CismContainer) {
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
                Card(colors = CardDefaults.cardColors(containerColor = ExecCard), modifier = Modifier.fillMaxWidth().border(1.dp, if (cv.is2026Delta) ExecGold else ExecNavy, RoundedCornerShape(10.dp))) {
                    Column(Modifier.padding(12.dp)) {
                        Text("[${cv.category}] #${cv.rankOrder} • ${cv.title}", color = if (cv.category == "EXAM_TRAP") ExecCrimson else ExecGold, fontWeight = FontWeight.Bold, fontSize = 13.sp)
                        Spacer(Modifier.height(4.dp))
                        Text(cv.bodyMd, color = ExecIvory, fontSize = 12.sp, lineHeight = 18.sp)
                        if (cv.mnemonic.isNotBlank()) {
                            Spacer(Modifier.height(4.dp))
                            Text("Golden Rule: ${cv.mnemonic}", color = ExecSoftGold, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun CismImportPane(lastImport: ImportSummary?, onLaunchFileImport: () -> Unit) {
    Card(colors = CardDefaults.cardColors(containerColor = ExecCard), modifier = Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
            Text("OFFLINE CISM BANK IMPORTER (ZERO INTERNET)", color = ExecGold, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 13.sp)
            Text("Import local QAE-compatible JSON (bank_schema_v1), CSV, Markdown Q&A, Anki .apkg, or plain-text PDFs directly into offline SQLite via SAF.", color = ExecIvory, fontSize = 13.sp)
            Button(
                onClick = onLaunchFileImport,
                colors = ButtonDefaults.buttonColors(containerColor = ExecGold, contentColor = ExecCharcoal),
                modifier = Modifier.fillMaxWidth(),
            ) { Text("Pick Local Study File (SAF)", fontWeight = FontWeight.Bold) }
            if (lastImport != null) {
                Text("Imported (${lastImport.format}): +${lastImport.questionsImported} questions, +${lastImport.flashcardsImported} flashcards.", color = ExecEmerald, fontFamily = FontFamily.Monospace, fontSize = 12.sp)
            }
        }
    }
}
