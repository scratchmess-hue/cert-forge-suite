package com.certforge.ccnpnexus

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
import com.certforge.ccnpnexus.di.CcnpContainer
import com.certforge.ccnpnexus.model.ImportSummary
import com.certforge.ccnpnexus.ui.screens.*
import com.certforge.ccnpnexus.ui.theme.*

class MainActivity : ComponentActivity() {
    private lateinit var container: CcnpContainer

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        container = CcnpContainer(this)
        setContent {
            CcnpTheme {
                CcnpNexusRoot(container = container, readUri = ::readUri)
            }
        }
    }

    private fun readUri(uri: Uri): Pair<String, ByteArray>? = runCatching {
        var name = "ccnp_bank.json"
        contentResolver.query(uri, null, null, null, null)?.use { c ->
            val i = c.getColumnIndex(OpenableColumns.DISPLAY_NAME)
            if (i >= 0 && c.moveToFirst()) name = c.getString(i) ?: name
        }
        val bytes = contentResolver.openInputStream(uri)?.use { it.readBytes() } ?: return null
        name to bytes
    }.getOrNull()
}

@Composable
private fun CcnpNexusRoot(container: CcnpContainer, readUri: (Uri) -> Pair<String, ByteArray>?) {
    var activeTab by remember { mutableIntStateOf(0) }
    var examTrack by remember { mutableStateOf("ALL") }
    var examMode by remember { mutableStateOf(CcnpExamMode.STUDY) }
    var lastImport by remember { mutableStateOf<ImportSummary?>(null) }

    val openDoc = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        if (uri != null) {
            readUri(uri)?.let { (name, bytes) ->
                lastImport = container.repository.importPayload(container.bankImporter.parseBytes(name, bytes))
            }
        }
    }

    val labels = listOf("Tracks", "Academy", "CLI Lab", "Exam", "Math/Vault")
    Scaffold(
        containerColor = TermBg,
        bottomBar = {
            NavigationBar(containerColor = TermSurface) {
                labels.forEachIndexed { i, lbl ->
                    NavigationBarItem(
                        selected = activeTab == i,
                        onClick = { activeTab = i },
                        icon = {
                            Text(
                                when (i) { 0 -> "8T"; 1 -> "DOC"; 2 -> "CLI"; 3 -> "EXM"; else -> "RF" },
                                fontFamily = FontFamily.Monospace,
                                fontWeight = FontWeight.Bold,
                                fontSize = 12.sp,
                                color = if (activeTab == i) TermEmerald else TermMuted,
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
                0 -> TracksDashboardScreen(
                    container = container,
                    onNavigateTab = { activeTab = it },
                    onSelectTrackExam = { trk -> examTrack = trk; examMode = CcnpExamMode.PAPER_MOCK; activeTab = 3 },
                    onLaunchPunisher = { examTrack = "ALL"; examMode = CcnpExamMode.PUNISHER; activeTab = 3 },
                )
                1 -> CcnpAcademyScreen(container)
                2 -> MultiOsCliLabScreen(container)
                3 -> PerPaperExamScreen(container, initialTrack = examTrack, initialMode = examMode)
                else -> MathVaultScreen(container, lastImport) { openDoc.launch(arrayOf("*/*")) }
            }
        }
    }
}
