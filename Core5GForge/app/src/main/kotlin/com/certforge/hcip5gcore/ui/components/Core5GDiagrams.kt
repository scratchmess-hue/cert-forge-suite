package com.certforge.hcip5gcore.ui.components

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.certforge.hcip5gcore.ui.theme.*
import kotlinx.coroutines.delay

private data class LadderHop(val fromIdx: Int, val toIdx: Int, val label: String, val iface: String, val note: String)
private data class LadderSpec(val title: String, val nodes: List<String>, val hops: List<LadderHop>)

private fun ladderForType(type: String): LadderSpec = when (type.uppercase()) {
    "PDU_SESSION" -> LadderSpec(
        "5G SA PDU Session Establishment (TS 23.502 §4.3.2.2)",
        listOf("UE", "gNB", "AMF", "SMF", "UPF"),
        listOf(
            LadderHop(0, 2, "1. PDU Session Est. Req (S-NSSAI, DNN)", "N1/NAS", "UE sends N1 SM container inside UL NAS Transport."),
            LadderHop(2, 3, "2. Nsmf_PDUSession_CreateSMContext", "N11/HTTP2", "AMF selects SMF via NRF using S-NSSAI + DNN + TAI."),
            LadderHop(3, 4, "3. PFCP Session Establishment Req (PDR/FAR/QER)", "N4/UDP:8805", "SMF programs UDG/UPF packet detection & forwarding rules."),
            LadderHop(4, 3, "4. PFCP Session Est. Resp (CN Tunnel TEID)", "N4/UDP:8805", "UDG allocates N3 GTP-U TEID and returns to SMF."),
            LadderHop(3, 2, "5. Namf_Communication_N1N2MessageTransfer", "N11/HTTP2", "SMF passes N2 SM info (QoS/5QI) + N1 Accept to AMF."),
            LadderHop(2, 1, "6. NGAP PDU Session Resource Setup Req", "N2/SCTP", "gNB establishes DRB and returns AN Tunnel Info."),
            LadderHop(3, 4, "7. PFCP Session Modification (gNB TEID)", "N4/UDP:8805", "SMF updates FAR on UDG with gNB DL GTP-U TEID."),
        ),
    )
    "N4_PFCP" -> LadderSpec(
        "N4 PFCP Association & Session Control (TS 29.244)",
        listOf("UNC-SMF", "N4-UDP", "UDG-UPF"),
        listOf(
            LadderHop(0, 2, "1. PFCP Association Setup Request (Node ID)", "UDP:8805", "SMF initiates N4 association with UDG UPF."),
            LadderHop(2, 0, "2. PFCP Association Setup Response (UPF Features)", "UDP:8805", "UDG advertises FTUP, HECH, URR, QER capabilities."),
            LadderHop(0, 2, "3. PFCP Heartbeat Req / Resp", "UDP:8805", "Recovery Time Stamp detects peer restart."),
            LadderHop(0, 2, "4. PFCP Session Est (PDR+FAR+QER+URR)", "UDP:8805", "Binds N3/N6 tunnels, 5QI QoS, and usage reporting."),
            LadderHop(2, 0, "5. PFCP Session Report Req (Downlink Data)", "UDP:8805", "Triggers AMF paging for CM-IDLE UE."),
        ),
    )
    "XN_N2_HANDOVER" -> LadderSpec(
        "5G SA Xn / N2 Handover & Path Switch (TS 23.502 §4.9.1)",
        listOf("S-gNB", "T-gNB", "AMF", "SMF", "UPF"),
        listOf(
            LadderHop(0, 1, "1. XnAP Handover Request / Ack", "Xn-C", "Direct gNB-to-gNB prep (or N2 HO via AMF if no Xn)."),
            LadderHop(1, 2, "2. N2 Path Switch Request (T-gNB TEID)", "N2/NGAP", "Target gNB notifies AMF after UE RRC Reconfig Complete."),
            LadderHop(2, 3, "3. Nsmf_PDUSession_UpdateSMContext", "N11/HTTP2", "AMF forwards target AN tunnel info to SMF."),
            LadderHop(3, 4, "4. PFCP Session Modification (DL FAR Switch)", "N4/PFCP", "UDG sends End Marker to S-gNB and switches DL path."),
            LadderHop(2, 1, "5. N2 Path Switch Request Ack", "N2/NGAP", "Target gNB releases source gNB context via Xn."),
        ),
    )
    "EPS_FALLBACK" -> LadderSpec(
        "Vo5G / EPS Fallback via N26 (TS 23.502 §4.13.6)",
        listOf("UE", "gNB", "AMF", "MME", "IMS/UPCF"),
        listOf(
            LadderHop(0, 4, "1. SIP INVITE (5QI=5 IMS Signalling)", "N6/IMS", "UE initiates voice call over 5G SA PDU session."),
            LadderHop(4, 2, "2. QoS Flow Setup for 5QI=1 Voice -> Trigger EPSFB", "N7/N11", "gNB rejects 5QI=1 over NR and triggers Redirection/HO."),
            LadderHop(2, 3, "3. N26 Forward Relocation Req (5G->4G Context)", "N26/GTPv2", "AMF transfers mapped EPS bearer context to MME."),
            LadderHop(1, 0, "4. MobilityFromNRCommand -> E-UTRA", "Uu/RRC", "UE moves to 4G LTE eNodeB for VoLTE bearer (QCI=1)."),
            LadderHop(3, 4, "5. Dedicated QCI=1 Bearer Established", "S5/Gx", "Voice media flows over LTE; UE returns to 5G post-call."),
        ),
    )
    "NRF_DISCOVERY" -> LadderSpec(
        "SBI HTTP/2 NF Registration & NRF Discovery (TS 29.510)",
        listOf("AMF", "NRF", "UDM-Grp", "SMF"),
        listOf(
            LadderHop(2, 1, "1. PUT /nnrf-nfm/v1/nf-instances/{id} (GroupId)", "N10/SBI", "UDM registers SUPI range + GroupId + NFProfile."),
            LadderHop(3, 1, "2. PUT /nnrf-nfm/v1/nf-instances/{id} (S-NSSAI,DNN)", "N11/SBI", "SMF registers served TAIs, DNNs, and Slices."),
            LadderHop(0, 1, "3. GET /nnrf-disc/v1/nf-instances?target-nf-type=SMF", "N11/SBI", "AMF queries NRF with S-NSSAI + DNN + TAI."),
            LadderHop(1, 0, "4. 200 OK (Candidate SMF NFProfiles + Priority)", "HTTP/2", "AMF caches NFProfile until validityPeriod expires."),
            LadderHop(0, 3, "5. Direct SBI Call + OAuth2 Bearer Token", "N11/TLS", "AMF invokes SMF CreateSMContext with NRF token."),
        ),
    )
    else -> LadderSpec(
        "5G SA Initial Registration & 5G-AKA Auth (TS 23.502 §4.2.2.2)",
        listOf("UE", "gNB", "AMF", "AUSF", "UDM"),
        listOf(
            LadderHop(0, 1, "1. RRC Setup + Registration Req (SUCI)", "Uu/N1", "UE conceals SUPI as SUCI (Profile A/B ECIES)."),
            LadderHop(1, 2, "2. NGAP Initial UE Message (Selected PLMN)", "N2/SCTP", "gNB selects AMF via NNSF or requested 5G-S-TMSI."),
            LadderHop(2, 3, "3. Nausf_UEAuthentication_Authenticate Req", "N12/SBI", "AMF sends SUCI + Serving Network Name to AUSF."),
            LadderHop(3, 4, "4. Nudm_UEAuthentication_Get (SIDF De-conceal)", "N13/SBI", "UDM SIDF decrypts SUCI -> SUPI & returns 5G HE AV."),
            LadderHop(2, 0, "5. NAS Auth Req (RAND, AUTN) -> Auth Resp (RES*)", "N1/NAS", "Mutual 5G-AKA verification; AUSF validates HXRES*."),
            LadderHop(2, 4, "6. Nudm_SDM_Get (Subscribed S-NSSAI & DNN)", "N8/SBI", "AMF fetches mobility subscription & sends Reg Accept."),
        ),
    )
}

@Composable
fun SignalingLadderCard(diagramType: String, modifier: Modifier = Modifier) {
    val spec = remember(diagramType) { ladderForType(diagramType) }
    var activeStep by remember(diagramType) { mutableIntStateOf(0) }
    var playing by remember(diagramType) { mutableStateOf(false) }

    LaunchedEffect(playing, diagramType) {
        while (playing) {
            delay(1300L)
            activeStep = (activeStep + 1) % spec.hops.size
        }
    }

    Card(
        modifier = modifier.fillMaxWidth().border(1.dp, SignalCyan.copy(alpha = 0.35f), RoundedCornerShape(12.dp)),
        colors = CardDefaults.cardColors(containerColor = NocCard),
        shape = RoundedCornerShape(12.dp),
    ) {
        Column(modifier = Modifier.padding(12.dp)) {
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Text(spec.title, color = SignalCyan, fontSize = 13.sp, fontWeight = FontWeight.Bold, modifier = Modifier.weight(1f))
                Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    FilledTonalButton(
                        onClick = { playing = !playing },
                        contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                    ) { Text(if (playing) "Pause" else "Animate", fontSize = 11.sp) }
                    OutlinedButton(
                        onClick = {
                            playing = false
                            activeStep = (activeStep + 1) % spec.hops.size
                        },
                        contentPadding = PaddingValues(horizontal = 10.dp, vertical = 4.dp),
                    ) { Text("Step ${activeStep + 1}/${spec.hops.size}", fontSize = 11.sp) }
                }
            }

            Spacer(Modifier.height(8.dp))

            // Node headers
            Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                spec.nodes.forEach { n ->
                    Box(
                        modifier = Modifier
                            .background(NocSlateBg, RoundedCornerShape(6.dp))
                            .border(1.dp, SignalCyan.copy(alpha = 0.5f), RoundedCornerShape(6.dp))
                            .padding(horizontal = 8.dp, vertical = 4.dp),
                    ) {
                        Text(n, color = NocTextPrimary, fontFamily = FontFamily.Monospace, fontSize = 11.sp, fontWeight = FontWeight.Bold)
                    }
                }
            }

            Spacer(Modifier.height(6.dp))

            Canvas(
                modifier = Modifier
                    .fillMaxWidth()
                    .height((spec.hops.size * 30 + 20).dp)
                    .background(NocSlateBg, RoundedCornerShape(8.dp)),
            ) {
                val n = spec.nodes.size
                val colW = size.width / n
                val dash = PathEffect.dashPathEffect(floatArrayOf(8f, 6f), 0f)
                for (i in 0 until n) {
                    val x = colW * i + colW / 2f
                    drawLine(
                        color = Color(0xFF2B4166),
                        start = Offset(x, 8f),
                        end = Offset(x, size.height - 8f),
                        strokeWidth = 2f,
                        pathEffect = dash,
                    )
                }

                spec.hops.forEachIndexed { idx, hop ->
                    val y = 24f + idx * ((size.height - 36f) / spec.hops.size.coerceAtLeast(1))
                    val x1 = colW * hop.fromIdx + colW / 2f
                    val x2 = colW * hop.toIdx + colW / 2f
                    val isActive = idx == activeStep
                    val lineColor = when {
                        isActive -> SignalAmber
                        idx < activeStep -> SignalCyan
                        else -> Color(0xFF47628A)
                    }
                    drawLine(
                        color = lineColor,
                        start = Offset(x1, y),
                        end = Offset(x2, y),
                        strokeWidth = if (isActive) 5f else 2.5f,
                    )
                    val dir = if (x2 >= x1) 1f else -1f
                    drawLine(lineColor, Offset(x2, y), Offset(x2 - dir * 12f, y - 6f), strokeWidth = if (isActive) 4f else 2.5f)
                    drawLine(lineColor, Offset(x2, y), Offset(x2 - dir * 12f, y + 6f), strokeWidth = if (isActive) 4f else 2.5f)
                    if (isActive) {
                        drawCircle(SignalAmber, radius = 7f, center = Offset((x1 + x2) / 2f, y))
                    }
                }
            }

            Spacer(Modifier.height(8.dp))
            val cur = spec.hops[activeStep]
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .background(NocSlateBg, RoundedCornerShape(8.dp))
                    .padding(10.dp),
            ) {
                Text("${cur.label}  [${cur.iface}]", color = SignalAmber, fontFamily = FontFamily.Monospace, fontSize = 12.sp, fontWeight = FontWeight.Bold)
                Spacer(Modifier.height(2.dp))
                Text(cur.note, color = NocTextPrimary, fontSize = 12.sp)
            }
        }
    }
}
