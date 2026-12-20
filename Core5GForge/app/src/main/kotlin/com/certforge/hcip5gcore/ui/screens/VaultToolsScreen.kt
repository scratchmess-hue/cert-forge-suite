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
import com.certforge.hcip5gcore.engine.FsrsRating
import com.certforge.hcip5gcore.engine.TelecomCalculators
import com.certforge.hcip5gcore.model.ImportSummary
import com.certforge.hcip5gcore.ui.theme.*

@Composable
fun VaultToolsScreen(
    container: Core5GContainer,
    lastImport: ImportSummary?,
    onLaunchFileImport: () -> Unit,
) {
    var subTab by remember { mutableIntStateOf(0) }
    val subTabs = listOf("FSRS Cards", "Cheatsheets", "Cram Vault", "5G Math", "Import")

    Column(Modifier.fillMaxSize().background(NocSlateBg).padding(horizontal = 12.dp, vertical = 8.dp)) {
        Row(
            modifier = Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()),
            horizontalArrangement = Arrangement.spacedBy(6.dp),
        ) {
            subTabs.forEachIndexed { idx, label ->
                FilterChip(selected = subTab == idx, onClick = { subTab = idx }, label = { Text(label, fontSize = 11.sp) })
            }
        }
        Spacer(Modifier.height(8.dp))

        when (subTab) {
            0 -> FsrsFlashcardsPane(container)
            1 -> CheatsheetsPane(container)
            2 -> CramVaultPane(container)
            3 -> FiveGMathPane()
            else -> OfflineImportPane(lastImport, onLaunchFileImport)
        }
    }
}

@Composable
private fun FsrsFlashcardsPane(container: Core5GContainer) {
    val decks = remember { listOf("ALL") + container.repository.getDeckNames() }
    var selectedDeck by remember { mutableStateOf("ALL") }
    val cards = remember(selectedDeck) { container.repository.getFlashcards(selectedDeck) }
    var idx by remember(selectedDeck) { mutableIntStateOf(0) }
    var flipped by remember(selectedDeck, idx) { mutableStateOf(false) }

    Column(Modifier.fillMaxSize()) {
        Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            decks.forEach { d ->
                FilterChip(selected = selectedDeck == d, onClick = { selectedDeck = d; idx = 0 }, label = { Text(d, fontSize = 10.sp) })
            }
        }
        Spacer(Modifier.height(10.dp))
        if (cards.isEmpty()) {
            Text("No flashcards in deck.", color = NocTextMuted)
            return
        }
        val card = cards[idx.coerceIn(0, cards.lastIndex)]
        val state = remember(card.id, idx) { container.repository.getFsrsState(card.id) }
        val now = System.currentTimeMillis()

        Card(
            colors = CardDefaults.cardColors(containerColor = NocCard),
            modifier = Modifier
                .fillMaxWidth()
                .weight(1f)
                .border(1.5.dp, SignalCyan.copy(alpha = 0.5f), RoundedCornerShape(14.dp))
                .clickable { flipped = !flipped },
            shape = RoundedCornerShape(14.dp),
        ) {
            Column(Modifier.fillMaxSize().padding(16.dp), verticalArrangement = Arrangement.SpaceBetween) {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                    Text("${card.deckName} • ${card.cardType}", color = SignalCyan, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                    Text("${idx + 1}/${cards.size} • Reps:${state.reps}", color = SignalAmber, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                }
                Column(Modifier.weight(1f), verticalArrangement = Arrangement.Center) {
                    Text(if (!flipped) "FRONT (Tap to Flip)" else "VERIFIED ANSWER", color = NocTextMuted, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
                    Spacer(Modifier.height(8.dp))
                    Text(
                        if (!flipped) card.front else card.back,
                        color = if (!flipped) NocTextPrimary else SignalEmerald,
                        fontSize = 16.sp,
                        lineHeight = 23.sp,
                        fontWeight = if (!flipped) FontWeight.SemiBold else FontWeight.Normal,
                    )
                    if (!flipped && card.hint.isNotBlank()) {
                        Spacer(Modifier.height(12.dp))
                        Text("Hint: ${card.hint}", color = SignalAmber, fontSize = 12.sp)
                    }
                }
                Text("FSRS-4.5 Stability: ${"%.1f".format(state.stability)}d • Diff: ${"%.1f".format(state.difficulty)}", color = NocTextMuted, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
            }
        }

        Spacer(Modifier.height(10.dp))
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            FsrsRating.entries.forEach { rating ->
                val intervalLbl = container.fsrsEngine.previewIntervalLabel(state, rating, now)
                Button(
                    onClick = {
                        val updated = container.fsrsEngine.schedule(state, rating, System.currentTimeMillis())
                        container.repository.saveFsrsState(updated)
                        flipped = false
                        idx = (idx + 1) % cards.size
                    },
                    modifier = Modifier.weight(1f),
                    contentPadding = PaddingValues(vertical = 8.dp, horizontal = 2.dp),
                ) {
                    Column(horizontalAlignment = Alignment.CenterHorizontally) {
                        Text(rating.label, fontSize = 11.sp, fontWeight = FontWeight.Bold)
                        Text(intervalLbl, fontFamily = FontFamily.Monospace, fontSize = 9.sp)
                    }
                }
            }
        }
    }
}

@Composable
private fun CheatsheetsPane(container: Core5GContainer) {
    val sheets = remember { container.repository.getCheatsheets() }
    var filter by remember { mutableStateOf("") }
    var fontScale by remember { mutableFloatStateOf(1f) }

    Column(Modifier.fillMaxSize()) {
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp), verticalAlignment = Alignment.CenterVertically) {
            OutlinedTextField(
                value = filter,
                onValueChange = { filter = it },
                label = { Text("Filter tables / commands / 5QI...", fontSize = 11.sp) },
                singleLine = true,
                modifier = Modifier.weight(1f),
            )
            OutlinedButton(onClick = { fontScale = if (fontScale >= 1.3f) 0.9f else fontScale + 0.15f }) {
                Text("${(fontScale * 100).toInt()}%", fontFamily = FontFamily.Monospace, fontSize = 11.sp)
            }
        }
        Spacer(Modifier.height(8.dp))
        val visible = sheets.filter {
            filter.isBlank() || it.title.contains(filter, true) || it.rows.any { r -> r.any { c -> c.contains(filter, true) } }
        }
        LazyColumn(verticalArrangement = Arrangement.spacedBy(10.dp)) {
            items(visible) { cs ->
                Card(colors = CardDefaults.cardColors(containerColor = NocSurface), modifier = Modifier.fillMaxWidth()) {
                    Column(Modifier.padding(12.dp)) {
                        Text("${cs.category} • ${cs.title}", color = SignalCyan, fontWeight = FontWeight.Bold, fontSize = (14 * fontScale).sp)
                        Spacer(Modifier.height(6.dp))
                        Row(Modifier.horizontalScroll(rememberScrollState())) {
                            Column {
                                if (cs.headers.isNotEmpty()) {
                                    Row(Modifier.background(NocCard).padding(6.dp)) {
                                        cs.headers.forEach { h ->
                                            Text(h, color = SignalAmber, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = (11 * fontScale).sp, modifier = Modifier.width(130.dp).padding(end = 6.dp))
                                        }
                                    }
                                }
                                cs.rows.forEachIndexed { rIdx, row ->
                                    Row(Modifier.background(if (rIdx % 2 == 0) NocSlateBg else NocSurface).padding(6.dp)) {
                                        row.forEach { cell ->
                                            Text(cell, color = NocTextPrimary, fontFamily = FontFamily.Monospace, fontSize = (10.5f * fontScale).sp, modifier = Modifier.width(130.dp).padding(end = 6.dp))
                                        }
                                    }
                                }
                            }
                        }
                        if (cs.notesMd.isNotBlank()) {
                            Spacer(Modifier.height(6.dp))
                            Text(cs.notesMd, color = NocTextMuted, fontSize = (11 * fontScale).sp)
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun CramVaultPane(container: Core5GContainer) {
    var cat by remember { mutableStateOf("ALL") }
    val cats = listOf("ALL", "EXAM_TRAP", "MUST_MEMORIZE", "MNEMONIC", "VENDOR_MINDSET", "DELTA_2026")
    val itemsList = remember(cat) { container.repository.getCramVault(cat) }

    Column(Modifier.fillMaxSize()) {
        Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            cats.forEach { c ->
                FilterChip(selected = cat == c, onClick = { cat = c }, label = { Text(c.replace('_', ' '), fontSize = 10.sp) })
            }
        }
        Spacer(Modifier.height(8.dp))
        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            items(itemsList) { cv ->
                Card(
                    colors = CardDefaults.cardColors(containerColor = NocCard),
                    modifier = Modifier.fillMaxWidth().border(1.dp, if (cv.is2026Delta) SignalAmber else NocSurface, RoundedCornerShape(10.dp)),
                ) {
                    Column(Modifier.padding(12.dp)) {
                        Text("[${cv.category}] #${cv.rankOrder} • ${cv.title}", color = if (cv.category == "EXAM_TRAP") SignalRed else SignalCyan, fontWeight = FontWeight.Bold, fontSize = 13.sp)
                        Spacer(Modifier.height(4.dp))
                        Text(cv.bodyMd, color = NocTextPrimary, fontSize = 12.sp, lineHeight = 18.sp)
                        if (cv.mnemonic.isNotBlank()) {
                            Spacer(Modifier.height(6.dp))
                            Text("Key Rule / Mnemonic: ${cv.mnemonic}", color = SignalAmber, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun FiveGMathPane() {
    var fiveQiInput by remember { mutableStateOf("1") }
    var cnDelayInput by remember { mutableStateOf("20") }
    var sstInput by remember { mutableStateOf("1") }
    var sdInput by remember { mutableStateOf("010203") }
    var supiInput by remember { mutableStateOf("suci-0-460-00-0001-1-27-a1b2c3d4e5f6") }
    var tacInput by remember { mutableStateOf("0001A2") }

    val qi = fiveQiInput.toIntOrNull()?.let { TelecomCalculators.lookup5Qi(it) }
    val ranPdb = TelecomCalculators.effectiveRanPdbMs(fiveQiInput.toIntOrNull() ?: 1, cnDelayInput.toIntOrNull() ?: 20)
    val snssai = TelecomCalculators.decodeSnssai(sstInput, sdInput)
    val supi = TelecomCalculators.decodeSupiOrSuci(supiInput)
    val guami = TelecomCalculators.decodeGuamiTai("460", "00", "01", "002", "03", tacInput)

    LazyColumn(verticalArrangement = Arrangement.spacedBy(10.dp)) {
        item {
            Card(colors = CardDefaults.cardColors(containerColor = NocCard), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    Text("1. 5QI QoS & PDB / PER CALCULATOR (TS 23.501)", color = SignalCyan, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        OutlinedTextField(value = fiveQiInput, onValueChange = { fiveQiInput = it }, label = { Text("5QI (1..85)") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(value = cnDelayInput, onValueChange = { cnDelayInput = it }, label = { Text("CN Delay (ms)") }, modifier = Modifier.weight(1f), singleLine = true)
                    }
                    if (qi != null) {
                        Text("Type: ${qi.resourceType} | Priority: ${qi.defaultPriority} | PDB: ${qi.packetDelayBudgetMs}ms | PER: ${qi.packetErrorRate}", color = SignalEmerald, fontFamily = FontFamily.Monospace, fontSize = 12.sp)
                        Text("Effective RAN PDB = ${ranPdb}ms | Service: ${qi.exampleService}", color = NocTextPrimary, fontSize = 12.sp)
                    } else {
                        Text("Enter standard 5QI (1,2,3,4,5,6,7,8,9,65,69,79,80,82,83,84,85).", color = SignalAmber, fontSize = 12.sp)
                    }
                }
            }
        }
        item {
            Card(colors = CardDefaults.cardColors(containerColor = NocCard), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    Text("2. S-NSSAI SLICE DECODER (8-bit SST + 24-bit SD)", color = SignalCyan, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        OutlinedTextField(value = sstInput, onValueChange = { sstInput = it }, label = { Text("SST (0-255)") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(value = sdInput, onValueChange = { sdInput = it }, label = { Text("SD Hex (6 hex)") }, modifier = Modifier.weight(1f), singleLine = true)
                    }
                    Text("${snssai.sstName} • Canonical: ${snssai.canonicalString} (Dec=${snssai.sdDecimal})", color = if (snssai.valid) SignalEmerald else SignalRed, fontFamily = FontFamily.Monospace, fontSize = 12.sp)
                    Text(snssai.notes, color = NocTextMuted, fontSize = 11.sp)
                }
            }
        }
        item {
            Card(colors = CardDefaults.cardColors(containerColor = NocCard), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    Text("3. SUPI / SUCI & PLMN / GUAMI / TAI PARSER", color = SignalCyan, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                    OutlinedTextField(value = supiInput, onValueChange = { supiInput = it }, label = { Text("SUCI or IMSI") }, modifier = Modifier.fillMaxWidth(), singleLine = true)
                    Text("Type: ${supi.type} | PLMN: ${supi.mcc}-${supi.mnc} | RI: ${supi.routingIndicator}", color = SignalEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                    Text("Scheme: ${supi.protectionScheme} | KeyID: ${supi.homeNetworkKeyId}", color = NocTextPrimary, fontSize = 11.sp)
                    OutlinedTextField(value = tacInput, onValueChange = { tacInput = it }, label = { Text("24-bit TAC (Hex)") }, modifier = Modifier.fillMaxWidth(), singleLine = true)
                    Text(guami.summary, color = SignalAmber, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                }
            }
        }
    }
}

@Composable
private fun OfflineImportPane(lastImport: ImportSummary?, onLaunchFileImport: () -> Unit) {
    Card(colors = CardDefaults.cardColors(containerColor = NocCard), modifier = Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
            Text("OFFLINE BANK IMPORTER (ZERO INTERNET)", color = SignalCyan, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 13.sp)
            Text("Import additional local study files directly into the offline SQLite bank via Android SAF:", color = NocTextPrimary, fontSize = 13.sp)
            Text("• JSON (schemas/bank_schema_v1.json)\n• CSV (questions or front/back flashcards)\n• Markdown / Plain-Text Q&A (.md / .txt)\n• Anki Shared Decks (.apkg)\n• Plain-Text Q&A PDFs (.pdf)", color = NocTextMuted, fontFamily = FontFamily.Monospace, fontSize = 12.sp)
            Button(
                onClick = onLaunchFileImport,
                colors = ButtonDefaults.buttonColors(containerColor = SignalCyan, contentColor = NocSlateBg),
                modifier = Modifier.fillMaxWidth(),
            ) { Text("Select Local File (SAF)", fontWeight = FontWeight.Bold) }
            if (lastImport != null) {
                Column(
                    modifier = Modifier
                        .fillMaxWidth()
                        .background(SignalEmerald.copy(alpha = 0.14f), RoundedCornerShape(8.dp))
                        .padding(10.dp),
                ) {
                    Text("IMPORT COMPLETE (${lastImport.format})", color = SignalEmerald, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                    Text("Added ${lastImport.questionsImported} question(s) and ${lastImport.flashcardsImported} flashcard(s).", color = NocTextPrimary, fontSize = 12.sp)
                }
            }
        }
    }
}
