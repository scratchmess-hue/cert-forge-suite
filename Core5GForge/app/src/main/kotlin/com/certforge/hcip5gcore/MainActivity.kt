package com.certforge.hcip5gcore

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
import com.certforge.hcip5gcore.di.Core5GContainer
import com.certforge.hcip5gcore.model.ImportSummary
import com.certforge.hcip5gcore.ui.screens.*
import com.certforge.hcip5gcore.ui.theme.*

class MainActivity : ComponentActivity() {
    private lateinit var container: Core5GContainer

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        container = Core5GContainer(this)
        setContent {
            Core5GTheme {
                Core5GForgeRoot(container = container, readUri = ::readUriBytesAndName)
            }
        }
    }

    private fun readUriBytesAndName(uri: Uri): Pair<String, ByteArray>? {
        return runCatching {
            var name = "local_bank.json"
            contentResolver.query(uri, null, null, null, null)?.use { c ->
                val idx = c.getColumnIndex(OpenableColumns.DISPLAY_NAME)
                if (idx >= 0 && c.moveToFirst()) name = c.getString(idx) ?: name
            }
            val bytes = contentResolver.openInputStream(uri)?.use { it.readBytes() } ?: return null
            name to bytes
        }.getOrNull()
    }
}

@Composable
private fun Core5GForgeRoot(
    container: Core5GContainer,
    readUri: (Uri) -> Pair<String, ByteArray>?,
) {
    var activeTab by remember { mutableIntStateOf(0) }
    var examLaunchMode by remember { mutableStateOf(Core5GExamMode.STUDY) }
    var lastImport by remember { mutableStateOf<ImportSummary?>(null) }

    val openDocLauncher = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        if (uri != null) {
            readUri(uri)?.let { (name, bytes) ->
                val parsed = container.bankImporter.parseBytes(name, bytes)
                lastImport = container.repository.importPayload(parsed)
            }
        }
    }

    val navLabels = listOf("NOC", "Academy", "MML Lab", "Exam", "Vault")

    Scaffold(
        containerColor = NocSlateBg,
        bottomBar = {
            NavigationBar(containerColor = NocSurface) {
                navLabels.forEachIndexed { idx, lbl ->
                    NavigationBarItem(
                        selected = activeTab == idx,
                        onClick = { activeTab = idx },
                        icon = {
                            Text(
                                when (idx) {
                                    0 -> "5G"
                                    1 -> "BK"
                                    2 -> ">_"
                                    3 -> "EX"
                                    else -> "VT"
                                },
                                fontFamily = FontFamily.Monospace,
                                fontWeight = FontWeight.Bold,
                                fontSize = 13.sp,
                                color = if (activeTab == idx) SignalCyan else NocTextMuted,
                            )
                        },
                        label = { Text(lbl, fontSize = 10.sp) },
                    )
                }
            }
        },
    ) { innerPadding ->
        Box(Modifier.fillMaxSize().padding(innerPadding)) {
            when (activeTab) {
                0 -> NocDashboardScreen(
                    container = container,
                    onNavigateTab = { activeTab = it },
                    onLaunchPunisher = {
                        examLaunchMode = Core5GExamMode.PUNISHER
                        activeTab = 3
                    },
                    onLaunchMockExam = {
                        examLaunchMode = Core5GExamMode.MOCK_90M
                        activeTab = 3
                    },
                )
                1 -> CourseworkAcademyScreen(container)
                2 -> MmlLabWorkbenchScreen(container)
                3 -> ExamAndPunisherScreen(container, initialMode = examLaunchMode)
                else -> VaultToolsScreen(
                    container = container,
                    lastImport = lastImport,
                    onLaunchFileImport = { openDocLauncher.launch(arrayOf("*/*")) },
                )
            }
        }
    }
}
