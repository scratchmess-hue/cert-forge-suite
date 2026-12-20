package com.certforge.gcpagentic.ui.components

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.certforge.gcpagentic.ui.theme.*

private data class ArchStage(val node: String, val protocol: String, val detail: String)

private fun specForCloudDiagram(type: String): Pair<String, List<ArchStage>> = when (type.uppercase()) {
    "SYNC_SSE_WEBHOOK" -> "A2A Task Transport: Sync JSON-RPC vs SSE vs Async Webhooks" to listOf(
        ArchStage("Sync JSON-RPC (tasks/send)", "HTTP POST <5s", "Immediate short-lived tool/agent lookups returning completed Artifact."),
        ArchStage("SSE Streaming (tasks/sendSubscribe)", "text/event-stream", "Live incremental status & token/progress updates over persistent HTTP."),
        ArchStage("Async Push Webhook", "PushNotificationConfig", "Long-running tasks (minutes/hours); remote A2A agent POSTs signed webhook callback."),
    )
    "SANDBOX_BOUNDARY" -> "Zero-Trust Sandbox & Security Perimeter" to listOf(
        ArchStage("1. Agent Gateway + Model Armor", "Ingress/Egress", "Blocks prompt injection, jailbreaks, and redacts PII/SDP on tool I/O."),
        ArchStage("2. SPIFFE Workload Identity", "spiffe://trust-domain", "Short-lived X.509/JWT SVIDs replace static API keys for least-privilege IAM."),
        ArchStage("3. GKE Sandbox (gVisor) + VPC-SC", "Kernel + Perimeter", "Isolates untrusted Python code execution & blocks data exfiltration."),
    )
    "CONTEXT_ROT_WATERFALL" -> "Context Rot Waterfall & Compaction Mitigation" to listOf(
        ArchStage("Turns 1–3 (<12k tokens)", "High Precision", "Clean system instructions + concise tool outputs -> peak reasoning accuracy."),
        ArchStage("Turns 4–8 (32k–64k tokens)", "Attention Dilution", "Verbose JSON payloads + stale error traces cause instruction drift / loops."),
        ArchStage("Mitigation: Subagent Isolation + Compaction", "ADK Memory Bank", "Offload verbose research to subagents; persist distilled facts in Memory Bank."),
    )
    "ADK_MULTI_AGENT" -> "Python ADK Multi-Agent Orchestration Patterns" to listOf(
        ArchStage("SequentialAgent", "Deterministic Pipeline", "Fixed ordered stages sharing session.state[output_key] without LLM routing cost."),
        ArchStage("ParallelAgent", "Concurrent Fan-Out", "Runs independent tool/research branches simultaneously to cut E2E RTT."),
        ArchStage("LoopAgent + Critic", "Bounded Hill-Climbing", "Iterates until max_iterations or EscalateEvent exits cleanly (prevents infinite loops)."),
    )
    "AGENT_GATEWAY_ARMOR" -> "Agent Gateway, Registry & Model Armor Governance" to listOf(
        ArchStage("Agent Registry", "Dynamic Discovery", "Central catalog for verified MCP servers & A2A Agent Cards (no hardcoded URLs)."),
        ArchStage("Model Armor Floor Settings", "Org Policy", "Org-level floor templates enforce mandatory prompt-injection & DLP thresholds."),
        ArchStage("HITL Approval Gate", "OAuth 2.0 + Confirm", "Pauses high-blast-radius mutations (prod deploys, refunds) for human approval."),
    )
    else -> "MCP (Agent-to-Tool) vs A2A (Agent-to-Agent) Protocol Architecture" to listOf(
        ArchStage("Orchestrator Agent (ADK / Agent Runtime)", "Vertex AI", "Coordinates multi-step reasoning, sessions, and Memory Bank."),
        ArchStage("MCP (Vertical: Agent -> Tools/Data)", "stdio / Streamable HTTP", "Discovers structured tools, schemas, and enterprise DB/API connectors on Cloud Run."),
        ArchStage("A2A (Horizontal: Agent <-> Peer Agent)", "/.well-known/agent.json", "Delegates autonomous sub-tasks across organizational/framework boundaries via Agent Cards."),
    )
}

@Composable
fun CloudArchitectureCard(diagramType: String) {
    val (title, stages) = remember(diagramType) { specForCloudDiagram(diagramType) }
    var activeIdx by remember(diagramType) { mutableIntStateOf(0) }
    val cs = MaterialTheme.colorScheme

    Card(
        colors = CardDefaults.cardColors(containerColor = cs.surfaceVariant),
        modifier = Modifier.fillMaxWidth().border(1.dp, cs.secondary.copy(alpha = 0.55f), RoundedCornerShape(12.dp)),
        shape = RoundedCornerShape(12.dp),
    ) {
        Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                Text(title, color = cs.primary, fontWeight = FontWeight.Bold, fontSize = 13.sp, modifier = Modifier.weight(1f))
                TextButton(onClick = { activeIdx = (activeIdx + 1) % stages.size }) {
                    Text("Focus ${activeIdx + 1}/${stages.size}", fontFamily = FontFamily.Monospace, fontSize = 11.sp)
                }
            }

            Canvas(
                modifier = Modifier
                    .fillMaxWidth()
                    .height(84.dp)
                    .background(cs.background, RoundedCornerShape(8.dp)),
            ) {
                if (diagramType.equals("CONTEXT_ROT_WATERFALL", ignoreCase = true)) {
                    // Draw Context Rot Accuracy Curve vs Token Growth
                    val path = Path().apply {
                        moveTo(20f, 18f)
                        cubicTo(size.width * 0.35f, 20f, size.width * 0.6f, 38f, size.width - 20f, size.height - 14f)
                    }
                    drawPath(path, color = CloudRed, style = Stroke(width = 4f))
                    val safePath = Path().apply {
                        moveTo(20f, 18f)
                        lineTo(size.width - 20f, 26f)
                    }
                    drawPath(safePath, color = CloudTeal, style = Stroke(width = 3.5f))
                } else {
                    val count = stages.size.coerceAtLeast(1)
                    val boxW = (size.width - 24f - (count - 1) * 18f) / count
                    stages.forEachIndexed { idx, _ ->
                        val x = 12f + idx * (boxW + 18f)
                        val isAct = idx == activeIdx
                        drawRoundRect(
                            color = if (isAct) CloudTeal else BlueprintBlue.copy(alpha = 0.75f),
                            topLeft = Offset(x, 18f),
                            size = Size(boxW, 48f),
                            cornerRadius = CornerRadius(10f, 10f),
                        )
                        if (idx < count - 1) {
                            drawLine(
                                color = CloudAmber,
                                start = Offset(x + boxW, 42f),
                                end = Offset(x + boxW + 18f, 42f),
                                strokeWidth = 3f,
                            )
                        }
                    }
                }
            }

            val st = stages[activeIdx]
            Column(Modifier.fillMaxWidth().background(cs.background, RoundedCornerShape(8.dp)).padding(10.dp)) {
                Text("${st.node}  [${st.protocol}]", color = cs.secondary, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                Spacer(Modifier.height(2.dp))
                Text(st.detail, color = cs.onBackground, fontSize = 12.sp)
            }
        }
    }
}
