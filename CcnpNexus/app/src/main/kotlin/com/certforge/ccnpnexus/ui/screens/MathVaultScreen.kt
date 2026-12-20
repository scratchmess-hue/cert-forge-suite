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
import com.certforge.ccnpnexus.engine.FsrsRating
import com.certforge.ccnpnexus.engine.NetworkMathEngine
import com.certforge.ccnpnexus.model.ImportSummary
import com.certforge.ccnpnexus.ui.theme.*

@Composable
fun MathVaultScreen(
    container: CcnpContainer,
    lastImport: ImportSummary?,
    onLaunchFileImport: () -> Unit,
) {
    var subTab by remember { mutableIntStateOf(0) }
    val tabs = listOf("Net/RF Math", "FSRS Cards", "Cheatsheets", "Cram Vault", "Import")

    Column(Modifier.fillMaxSize().background(TermBg).padding(horizontal = 12.dp, vertical = 8.dp)) {
        Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            tabs.forEachIndexed { idx, lbl -> FilterChip(selected = subTab == idx, onClick = { subTab = idx }, label = { Text(lbl, fontSize = 11.sp) }) }
        }
        Spacer(Modifier.height(8.dp))
        when (subTab) {
            0 -> NetworkRfMathPane()
            1 -> CcnpFsrsPane(container)
            2 -> CcnpCheatsheetsPane(container)
            3 -> CcnpCramPane(container)
            else -> CcnpImportPane(lastImport, onLaunchFileImport)
        }
    }
}

@Composable
private fun NetworkRfMathPane() {
    var cidr by remember { mutableStateOf("10.20.30.77/26") }
    var sumInput by remember { mutableStateOf("10.10.4.0/24, 10.10.5.0/24, 10.10.6.0/24, 10.10.7.0/24") }
    var refBw by remember { mutableStateOf("10000") }
    var ifBw by remember { mutableStateOf("1000") }
    var repAd by remember { mutableStateOf("28160") }
    var succFd by remember { mutableStateOf("30720") }
    var cir by remember { mutableStateOf("10000000") }
    var bc by remember { mutableStateOf("125000") }
    var txDbm by remember { mutableStateOf("17") }
    var lossDb by remember { mutableStateOf("2") }
    var gainDbi by remember { mutableStateOf("5") }
    var distKm by remember { mutableStateOf("0.05") }
    var freqMhz by remember { mutableStateOf("6175") }
    var rssi by remember { mutableStateOf("-62") }

    val sub = NetworkMathEngine.calculateIpv4Subnet(cidr)
    val summary = NetworkMathEngine.summarizeIpv4Prefixes(sumInput.split(','))
    val rt = NetworkMathEngine.computeOspfAndEigrp(refBw.toLongOrNull() ?: 10000L, ifBw.toLongOrNull() ?: 1000L, 100000L, 100L, repAd.toLongOrNull() ?: 28160L, succFd.toLongOrNull() ?: 30720L)
    val qos = NetworkMathEngine.computeTokenBucket(cir.toLongOrNull() ?: 10_000_000L, bc.toLongOrNull() ?: 125_000L)
    val rf = NetworkMathEngine.computeRf(txDbm.toDoubleOrNull() ?: 17.0, lossDb.toDoubleOrNull() ?: 2.0, gainDbi.toDoubleOrNull() ?: 5.0, distKm.toDoubleOrNull() ?: 0.05, freqMhz.toDoubleOrNull() ?: 6175.0, rssi.toDoubleOrNull() ?: -62.0, -92.0)

    LazyColumn(verticalArrangement = Arrangement.spacedBy(10.dp)) {
        item {
            Card(colors = CardDefaults.cardColors(containerColor = TermCard), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    Text("1. IPv4 VLSM / WILDCARD & ROUTE SUMMARIZATION", color = CiscoSky, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                    OutlinedTextField(cidr, { cidr = it }, label = { Text("IPv4 CIDR (e.g. 10.20.30.77/26)") }, singleLine = true, modifier = Modifier.fillMaxWidth())
                    if (sub.valid) {
                        Text("Net: ${sub.network} | Bcast: ${sub.broadcast} | Usable: ${sub.usableHosts}", color = TermEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                        Text("Range: ${sub.firstHost} – ${sub.lastHost} | Mask: ${sub.subnetMask} | Wildcard: ${sub.wildcardMask}", color = TermText, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                    } else Text(sub.error, color = PacketRed, fontSize = 11.sp)
                    OutlinedTextField(sumInput, { sumInput = it }, label = { Text("Prefixes to Summarize") }, singleLine = true, modifier = Modifier.fillMaxWidth())
                    Text("Summary: $summary", color = PacketOrange, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                }
            }
        }
        item {
            Card(colors = CardDefaults.cardColors(containerColor = TermCard), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    Text("2. OSPF COST, EIGRP FC (AD < FD) & QoS TOKEN BUCKET", color = CiscoSky, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(refBw, { refBw = it }, label = { Text("OSPF RefBW") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(ifBw, { ifBw = it }, label = { Text("Iface Mbps") }, modifier = Modifier.weight(1f), singleLine = true)
                    }
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(repAd, { repAd = it }, label = { Text("EIGRP AD") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(succFd, { succFd = it }, label = { Text("Succ. FD") }, modifier = Modifier.weight(1f), singleLine = true)
                    }
                    Text(rt.notes, color = if (rt.eigrpFeasibleSuccessor) TermEmerald else PacketOrange, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(cir, { cir = it }, label = { Text("CIR (bps)") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(bc, { bc = it }, label = { Text("Bc (bits)") }, modifier = Modifier.weight(1f), singleLine = true)
                    }
                    Text(qos.summary, color = CiscoSky, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                }
            }
        }
        item {
            Card(colors = CardDefaults.cardColors(containerColor = TermCard), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    Text("3. WIRELESS RF MATH (WLCOR 350-101: dBm/mW/EIRP/FSPL/SNR)", color = CiscoSky, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp)
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(txDbm, { txDbm = it }, label = { Text("Tx dBm") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(lossDb, { lossDb = it }, label = { Text("Loss dB") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(gainDbi, { gainDbi = it }, label = { Text("Gain dBi") }, modifier = Modifier.weight(1f), singleLine = true)
                    }
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedTextField(distKm, { distKm = it }, label = { Text("Dist km") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(freqMhz, { freqMhz = it }, label = { Text("Freq MHz") }, modifier = Modifier.weight(1f), singleLine = true)
                        OutlinedTextField(rssi, { rssi = it }, label = { Text("RSSI dBm") }, modifier = Modifier.weight(1f), singleLine = true)
                    }
                    Text("Power: ${"%.2f".format(rf.powerMw)} mW | EIRP: ${"%.1f".format(rf.eirpDbm)} dBm | FSPL: ${"%.1f".format(rf.fsplDb)} dB | SNR: ${"%.1f".format(rf.snrDb)} dB", color = TermEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                    Text(rf.wifiVerdict, color = TermText, fontSize = 12.sp)
                }
            }
        }
    }
}

@Composable
private fun CcnpFsrsPane(container: CcnpContainer) {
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
            colors = CardDefaults.cardColors(containerColor = TermCard),
            modifier = Modifier.fillMaxWidth().weight(1f).border(1.5.dp, CiscoCobalt, RoundedCornerShape(14.dp)).clickable { flipped = !flipped },
            shape = RoundedCornerShape(14.dp),
        ) {
            Column(Modifier.fillMaxSize().padding(16.dp), verticalArrangement = Arrangement.SpaceBetween) {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                    Text("${card.deckName} • ${card.cardType}", color = CiscoSky, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                    Text("${idx + 1}/${cards.size} • Reps:${state.reps}", color = TermEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                }
                Column(Modifier.weight(1f), verticalArrangement = Arrangement.Center) {
                    Text(if (!flipped) "PROMPT (Tap to Flip)" else "VERIFIED CISCO ANSWER", color = TermMuted, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
                    Spacer(Modifier.height(8.dp))
                    Text(if (!flipped) card.front else card.back, color = if (!flipped) TermText else TermEmerald, fontSize = 15.sp, lineHeight = 22.sp)
                }
                Text("FSRS Stability: ${"%.1f".format(state.stability)}d • Diff: ${"%.1f".format(state.difficulty)}", color = TermMuted, fontFamily = FontFamily.Monospace, fontSize = 10.sp)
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
private fun CcnpCheatsheetsPane(container: CcnpContainer) {
    val sheets = remember { container.repository.getCheatsheets() }
    var filter by remember { mutableStateOf("") }
    Column(Modifier.fillMaxSize()) {
        OutlinedTextField(filter, { filter = it }, label = { Text("Search AD, BGP, OSPF, EVPN, 802.11, RESTCONF, DCAI...") }, singleLine = true, modifier = Modifier.fillMaxWidth())
        Spacer(Modifier.height(8.dp))
        val vis = sheets.filter { filter.isBlank() || it.title.contains(filter, true) || it.rows.any { r -> r.any { c -> c.contains(filter, true) } } }
        LazyColumn(verticalArrangement = Arrangement.spacedBy(10.dp)) {
            items(vis) { sh ->
                Card(colors = CardDefaults.cardColors(containerColor = TermSurface), modifier = Modifier.fillMaxWidth()) {
                    Column(Modifier.padding(12.dp)) {
                        Text("${sh.category} • ${sh.title}", color = CiscoSky, fontWeight = FontWeight.Bold, fontSize = 14.sp)
                        Spacer(Modifier.height(6.dp))
                        Row(Modifier.horizontalScroll(rememberScrollState())) {
                            Column {
                                if (sh.headers.isNotEmpty()) {
                                    Row(Modifier.background(TermCard).padding(6.dp)) {
                                        sh.headers.forEach { h -> Text(h, color = TermEmerald, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 11.sp, modifier = Modifier.width(135.dp).padding(end = 6.dp)) }
                                    }
                                }
                                sh.rows.forEachIndexed { ri, row ->
                                    Row(Modifier.background(if (ri % 2 == 0) TermBg else TermSurface).padding(6.dp)) {
                                        row.forEach { cell -> Text(cell, color = TermText, fontFamily = FontFamily.Monospace, fontSize = 10.5.sp, modifier = Modifier.width(135.dp).padding(end = 6.dp)) }
                                    }
                                }
                            }
                        }
                        if (sh.notesMd.isNotBlank()) {
                            Spacer(Modifier.height(6.dp))
                            Text(sh.notesMd, color = TermMuted, fontSize = 11.sp)
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun CcnpCramPane(container: CcnpContainer) {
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
                Card(colors = CardDefaults.cardColors(containerColor = TermCard), modifier = Modifier.fillMaxWidth().border(1.dp, if (cv.is2026Delta) TermEmerald else TermSurface, RoundedCornerShape(10.dp))) {
                    Column(Modifier.padding(12.dp)) {
                        Text("[${cv.category}] #${cv.rankOrder} • ${cv.title}", color = if (cv.category == "EXAM_TRAP") PacketRed else CiscoSky, fontWeight = FontWeight.Bold, fontSize = 13.sp)
                        Spacer(Modifier.height(4.dp))
                        Text(cv.bodyMd, color = TermText, fontSize = 12.sp, lineHeight = 18.sp)
                        if (cv.mnemonic.isNotBlank()) {
                            Spacer(Modifier.height(4.dp))
                            Text("CLI / Protocol Rule: ${cv.mnemonic}", color = TermEmerald, fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun CcnpImportPane(lastImport: ImportSummary?, onLaunchFileImport: () -> Unit) {
    Card(colors = CardDefaults.cardColors(containerColor = TermCard), modifier = Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
            Text("OFFLINE CCNP BANK IMPORTER (ZERO INTERNET)", color = TermEmerald, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 13.sp)
            Text("Import local JSON (bank_schema_v1), CSV, Markdown Q&A, Anki .apkg, or plain-text PDFs directly into offline SQLite via SAF.", color = TermText, fontSize = 13.sp)
            Button(
                onClick = onLaunchFileImport,
                colors = ButtonDefaults.buttonColors(containerColor = CiscoCobalt, contentColor = TermText),
                modifier = Modifier.fillMaxWidth(),
            ) { Text("Select Local Study File (SAF)", fontWeight = FontWeight.Bold) }
            if (lastImport != null) {
                Text("Imported (${lastImport.format}): +${lastImport.questionsImported} questions, +${lastImport.flashcardsImported} flashcards.", color = TermEmerald, fontFamily = FontFamily.Monospace, fontSize = 12.sp)
            }
        }
    }
}
