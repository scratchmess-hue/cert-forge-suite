package com.certforge.gcpagentic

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
import com.certforge.gcpagentic.di.AgenticContainer
import com.certforge.gcpagentic.model.ImportSummary
import com.certforge.gcpagentic.ui.screens.*
import com.certforge.gcpagentic.ui.theme.AgenticTheme

class MainActivity : ComponentActivity() {
    private lateinit var container: AgenticContainer

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        container = AgenticContainer(this)
        setContent {
            var darkStudio by remember { mutableStateOf(true) }
            AgenticTheme(darkStudio = darkStudio) {
                AgenticStudioRoot(
                    container = container,
                    darkStudio = darkStudio,
                    onToggleTheme = { darkStudio = !darkStudio },
                    readUri = ::readUri,
                )
            }
        }
    }

    private fun readUri(uri: Uri): Pair<String, ByteArray>? = runCatching {
        var name = "paa_bank.json"
        contentResolver.query(uri, null, null, null, null)?.use { c ->
            val i = c.getColumnIndex(OpenableColumns.DISPLAY_NAME)
            if (i >= 0 && c.moveToFirst()) name = c.getString(i) ?: name
        }
        val bytes = contentResolver.openInputStream(uri)?.use { it.readBytes() } ?: return null
        name to bytes
    }.getOrNull()
}

@Composable
private fun AgenticStudioRoot(
    container: AgenticContainer,
    darkStudio: Boolean,
    onToggleTheme: () -> Unit,
    readUri: (Uri) -> Pair<String, ByteArray>?,
) {
    val cs = MaterialTheme.colorScheme
    var activeTab by remember { mutableIntStateOf(0) }
    var examMode by remember { mutableStateOf(AgenticExamMode.STUDY) }
    var lastImport by remember { mutableStateOf<ImportSummary?>(null) }

    val openDoc = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        if (uri != null) {
            readUri(uri)?.let { (name, bytes) ->
                lastImport = container.repository.importPayload(container.bankImporter.parseBytes(name, bytes))
            }
        }
    }

    val labels = listOf("Studio", "GEAR", "Gate-2", "Exam", "Econ/Vault")
    Scaffold(
        containerColor = cs.background,
        bottomBar = {
            NavigationBar(containerColor = cs.surface) {
                labels.forEachIndexed { i, lbl ->
                    NavigationBarItem(
                        selected = activeTab == i,
                        onClick = { activeTab = i },
                        icon = {
                            Text(
                                when (i) { 0 -> "AI"; 1 -> "ADK"; 2 -> "</>"; 3 -> "G1"; else -> "RAG" },
                                fontFamily = FontFamily.Monospace,
                                fontWeight = FontWeight.Bold,
                                fontSize = 12.sp,
                                color = if (activeTab == i) cs.secondary else cs.onSurfaceVariant,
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
                0 -> StudioDashboardScreen(
                    container = container,
                    darkStudio = darkStudio,
                    onToggleTheme = onToggleTheme,
                    onNavigateTab = { activeTab = it },
                    onLaunchGate1Mock = { examMode = AgenticExamMode.GATE1_120M; activeTab = 3 },
                    onLaunchPunisher = { examMode = AgenticExamMode.PUNISHER; activeTab = 3 },
                )
                1 -> GearAcademyScreen(container)
                2 -> Gate2CodeLabScreen(container)
                3 -> DualGateExamScreen(container, initialMode = examMode)
                else -> EconVaultScreen(container, lastImport) { openDoc.launch(arrayOf("*/*")) }
            }
        }
    }
}
