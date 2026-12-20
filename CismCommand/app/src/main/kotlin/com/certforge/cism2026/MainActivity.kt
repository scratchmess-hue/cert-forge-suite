package com.certforge.cism2026

import android.net.Uri
import android.os.Bundle
import android.provider.OpenableColumns
import androidx.activity.ComponentActivity
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp
import com.certforge.cism2026.di.CismContainer
import com.certforge.cism2026.model.ImportSummary
import com.certforge.cism2026.ui.screens.*
import com.certforge.cism2026.ui.theme.*

class MainActivity : ComponentActivity() {
    private lateinit var container: CismContainer

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        container = CismContainer(this)
        setContent {
            CismTheme {
                CismCommandRoot(container = container, readUri = ::readUri)
            }
        }
    }

    private fun readUri(uri: Uri): Pair<String, ByteArray>? = runCatching {
        var name = "cism_bank.json"
        contentResolver.query(uri, null, null, null, null)?.use { c ->
            val i = c.getColumnIndex(OpenableColumns.DISPLAY_NAME)
            if (i >= 0 && c.moveToFirst()) name = c.getString(i) ?: name
        }
        val bytes = contentResolver.openInputStream(uri)?.use { it.readBytes() } ?: return null
        name to bytes
    }.getOrNull()
}

@Composable
private fun CismCommandRoot(container: CismContainer, readUri: (Uri) -> Pair<String, ByteArray>?) {
    var activeTab by remember { mutableIntStateOf(0) }
    var examMode by remember { mutableStateOf(CismExamMode.STUDY) }
    var lastImport by remember { mutableStateOf<ImportSummary?>(null) }

    val openDoc = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        if (uri != null) {
            readUri(uri)?.let { (name, bytes) ->
                lastImport = container.repository.importPayload(container.bankImporter.parseBytes(name, bytes))
            }
        }
    }

    val labels = listOf("Board", "Playbook", "Tabletop", "Exam", "Risk/Vault")
    Scaffold(
        containerColor = ExecCharcoal,
        bottomBar = {
            NavigationBar(containerColor = ExecNavy) {
                labels.forEachIndexed { i, lbl ->
                    NavigationBarItem(
                        selected = activeTab == i,
                        onClick = { activeTab = i },
                        icon = {
                            Text(
                                when (i) { 0 -> "GOV"; 1 -> "DOC"; 2 -> "SIM"; 3 -> "QAE"; else -> "RSK" },
                                fontFamily = FontFamily.Monospace,
                                fontWeight = FontWeight.Bold,
                                fontSize = 12.sp,
                                color = if (activeTab == i) ExecGold else ExecMuted,
                            )
                        },
                        label = { Text(lbl, fontSize = 10.sp) },
                    )
                }
            }
        },
    ) { pad ->
        Box(Modifier.fillMaxSize().padding(pad)) {
            when (activeTab) {
                0 -> BoardroomDashboardScreen(
                    container = container,
                    onNavigateTab = { activeTab = it },
                    onLaunchMock = { examMode = CismExamMode.MOCK_240M; activeTab = 3 },
                    onLaunchPunisher = { examMode = CismExamMode.PUNISHER; activeTab = 3 },
                )
                1 -> PlaybookAcademyScreen(container)
                2 -> TabletopLabScreen(container)
                3 -> CismExamScreen(container, initialMode = examMode)
                else -> RiskVaultScreen(container, lastImport) { openDoc.launch(arrayOf("*/*")) }
            }
        }
    }
}
