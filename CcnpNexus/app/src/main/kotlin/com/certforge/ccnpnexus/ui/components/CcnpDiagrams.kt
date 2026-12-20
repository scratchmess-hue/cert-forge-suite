package com.certforge.ccnpnexus.ui.components

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.certforge.ccnpnexus.ui.theme.*

private data class FlowStage(val node: String, val badge: String, val note: String)

private fun flowSpec(type: String): Pair<String, List<FlowStage>> = when (type.uppercase()) {
    "BGP_BEST_PATH" -> "Cisco BGP 13-Step Best-Path Selection (N WLLA OMNI)" to listOf(
        FlowStage("1. Weight (Cisco Local, High)", "32768 local", "Local to router only; never advertised in BGP UPDATE."),
        FlowStage("2. Local Preference (High)", "Default 100", "iBGP AS-wide outbound exit selector."),
        FlowStage("3. Locally Originated -> AS-Path (Short)", "Originate/AS", "Prefer network/aggregate/redistribute, then shortest AS_PATH."),
        FlowStage("4. Origin (i < e < ?) -> MED (Low)", "IGP < EGP < ?", "MED compares inbound exits from the same neighbor AS."),
        FlowStage("5. eBGP > iBGP -> IGP Metric -> Router ID", "AD 20 vs 200", "Lowest IGP cost to NEXT_HOP, then oldest eBGP / lowest BGP RID."),
    )
    "STP_RSTP_MST" -> "STP / RSTP (802.1w) & MSTP (802.1s) Convergence" to listOf(
        FlowStage("1. Root Bridge Election", "Lowest BID", "Priority (4096 increments) + Extended Sys ID (VLAN) + MAC."),
        FlowStage("2. Root Port (RP) per Non-Root", "Lowest Cost", "Summed path cost -> Sender BID -> Sender Port ID -> Local Port ID."),
        FlowStage("3. Designated Port (DP) & Sync", "Proposal/Agree", "RSTP point-to-point sync achieves sub-second convergence."),
        FlowStage("4. PortFast / BPDU Guard / Root Guard", "L2 Hardening", "BPDU Guard err-disables edge ports receiving BPDUs; Root Guard prevents rogue root."),
    )
    "VXLAN_EVPN" -> "NX-OS VXLAN EVPN Fabric (RFC 7348 / RFC 7432)" to listOf(
        FlowStage("Underlay (OSPF/IS-IS/eBGP + PIM)", "ECMP Leaf-Spine", "Provides loopback reachability for VTEP NVE1 interfaces."),
        FlowStage("Control Plane (MP-BGP EVPN)", "RT1–RT5", "RT2 advertises MAC/IP; RT3 IMET BUM replication; RT5 IP Prefix."),
        FlowStage("Data Plane (NVE1 UDP:4789)", "24-bit VNI", "Encapsulates L2 frames across L3 fabric; Distributed Anycast GW."),
    )
    "SD_ACCESS" -> "Cisco SD-Access Campus Fabric (LISP + VXLAN + CTS)" to listOf(
        FlowStage("Control Plane Node (LISP)", "EID -> RLOC", "Maps endpoint IP/MAC (EID) to Fabric Edge switch RLOC."),
        FlowStage("Data Plane (VXLAN-GPO)", "UDP:4789 + SGT", "Carries 16-bit Scalable Group Tag (SGT) inside VXLAN header."),
        FlowStage("Policy Plane (Cisco ISE + CTS)", "SGACL", "Micro-segments traffic by SGT regardless of IP subnet."),
    )
    "MPLS_SR_TE" -> "Segment Routing MPLS / SRv6 & TI-LFA (SPCOR)" to listOf(
        FlowStage("IGP SID Distribution (IS-IS/OSPF)", "No LDP Needed", "Distributes Prefix-SIDs (SRGB global) & Adjacency-SIDs (local)."),
        FlowStage("SR-TE Policy & PCE", "Color + BSID", "Steers traffic via Segment List without per-flow RSVP state."),
        FlowStage("TI-LFA Fast Reroute", "<50ms", "Topology-Independent LFA guarantees post-convergence backup path."),
    )
    "WIFI_6E_7_ROAMING" -> "WLCOR v1.0: Wi-Fi 6E / 7 (802.11ax/be) & Fast Roaming" to listOf(
        FlowStage("6 GHz Discovery (PSC / RNR)", "WPA3 Mandatory", "Preferred Scanning Channels every 80 MHz + Reduced Neighbor Report."),
        FlowStage("AFC (Automated Freq Coord)", "Standard Power", "Required for 6 GHz outdoor/high-power APs to protect incumbents."),
        FlowStage("802.11r / 802.11k / 802.11v + MLO", "Wi-Fi 7 MLO", "FT fast BSS transition (<50ms) + Multi-Link Operation across 5/6 GHz."),
    )
    "EAP_8021X" -> "802.1X / EAP / Cisco ISE RADIUS & CoA Flow" to listOf(
        FlowStage("1. Supplicant <-> Authenticator", "EAPoL (L2)", "Switch/WLC holds port in unauthorized state allowing only EAPoL."),
        FlowStage("2. Authenticator <-> Cisco ISE", "RADIUS UDP:1812", "Relays EAP-TLS / PEAP inside RADIUS Access-Request."),
        FlowStage("3. ISE Authorization + CoA", "dACL / SGT / 1700", "Returns VLAN/dACL/SGT; RFC 5176 CoA (UDP 1700) dynamically changes posture."),
    )
    else -> "OSPF Neighbor FSM & Classic MTU ExStart Trap (RFC 2328)" to listOf(
        FlowStage("Down -> Init -> 2-Way", "Hello (10s/40s)", "Matches Area ID, Auth, Timers, Stub Flag, Subnet. DR/BDR elected at 2-Way."),
        FlowStage("ExStart (MTU MISMATCH TRAP!)", "DBD Seq / Master", "Highest Router ID is Master. Interface MTU mismatch stalls neighbors HERE!"),
        FlowStage("Exchange -> Loading -> Full", "LSR / LSU / LSAck", "Exchanges DBD summaries, requests missing LSAs (1–7), reaches FULL."),
    )
}

@Composable
fun CcnpTopologyCard(diagramType: String) {
    val (title, stages) = remember(diagramType) { flowSpec(diagramType) }
    var activeIdx by remember(diagramType) { mutableIntStateOf(0) }

    Card(
        colors = CardDefaults.cardColors(containerColor = TermCard),
        modifier = Modifier.fillMaxWidth().border(1.dp, CiscoCobalt.copy(alpha = 0.7f), RoundedCornerShape(12.dp)),
        shape = RoundedCornerShape(12.dp),
    ) {
        Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                Text(title, color = CiscoSky, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp, modifier = Modifier.weight(1f))
                OutlinedButton(
                    onClick = { activeIdx = (activeIdx + 1) % stages.size },
                    contentPadding = PaddingValues(horizontal = 10.dp, vertical = 2.dp),
                ) { Text("Hop ${activeIdx + 1}/${stages.size}", fontFamily = FontFamily.Monospace, fontSize = 10.sp) }
            }

            Canvas(Modifier.fillMaxWidth().height(64.dp).background(TermBg, RoundedCornerShape(8.dp))) {
                val n = stages.size.coerceAtLeast(1)
                val stepX = size.width / (n + 1)
                val cy = size.height / 2f
                for (i in 0 until n - 1) {
                    drawLine(
                        color = if (i < activeIdx) TermEmerald else Color(0xFF334155),
                        start = Offset(stepX * (i + 1), cy),
                        end = Offset(stepX * (i + 2), cy),
                        strokeWidth = 4f,
                    )
                }
                for (i in 0 until n) {
                    val cx = stepX * (i + 1)
                    val isAct = i == activeIdx
                    drawCircle(
                        color = if (isAct) PacketOrange else if (i < activeIdx) TermEmerald else CiscoCobalt,
                        radius = if (isAct) 16f else 11f,
                        center = Offset(cx, cy),
                    )
                }
            }

            val st = stages[activeIdx]
            Column(Modifier.fillMaxWidth().background(TermBg, RoundedCornerShape(8.dp)).padding(10.dp)) {
                Text("${st.node}  [${st.badge}]", color = TermEmerald, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = 12.sp)
                Spacer(Modifier.height(2.dp))
                Text(st.note, color = TermText, fontSize = 12.sp)
            }
        }
    }
}
